"""PinGoblin UPS HAT+ power logger: a complete example application (Raspberry Pi).

Uses the ups_hat library for everything a project that depends on the PinGoblin UPS HAT+
needs:

- Opens the board and reports a clear message if I2C or the board is missing.
- Logs the battery and power readings to a CSV file at a fixed interval.
- Prints every fault as it appears and clears, and every mains loss and return.
- Keeps the learned battery data in a state file between runs.
- Shuts the Pi down cleanly when the battery is low. The shutdown hook installed by
  `sudo ups-hat install` then switches the board off.

Run it in place of the ups-hat service (see the Complete example page of the API guide):

    sudo python3 ups_logger.py                       DUAL pack, log to /var/log/ups-hat/power.csv
    sudo python3 ups_logger.py --pack quad --cell-mah 3500
    python3 ups_logger.py --mock                     no hardware: a scripted power cut
"""
import argparse
import csv
import os
import signal
import subprocess
import sys
import time

from ups_hat import UPS, UPSError

FIELDS = ["time", "source", "vbat_v", "ibat_a", "soc_pct", "time_to_empty_h", "input_w", "output_w", "faults"]
LOWBATT_FLAG = "/run/ups-lowbatt"     # tells the shutdown hook this was a low-battery shutdown


def say(msg):
    print(time.strftime("%H:%M:%S ") + msg, flush=True)


def main(argv=None):
    ap = argparse.ArgumentParser(description="PinGoblin UPS HAT+ power logger")
    ap.add_argument("--pack", choices=["dual", "quad"], default="dual", help="UPS Pack type (default dual)")
    ap.add_argument("--cell-mah", type=float, default=3000, help="rated capacity of one cell (default 3000)")
    ap.add_argument("--interval", type=float, default=10, help="seconds between CSV rows (default 10)")
    ap.add_argument("--log", default="/var/log/ups-hat/power.csv", help="CSV file")
    ap.add_argument("--state", default="/var/lib/ups-hat/logger-state.json", help="learned battery data")
    ap.add_argument("--no-shutdown", action="store_true", help="log the low battery but do not shut down")
    ap.add_argument("--mock", action="store_true", help="simulated board with a scripted power cut")
    ap.add_argument("--polls", type=int, default=None, help="stop after this many polls")
    args = ap.parse_args(argv)

    if args.mock:
        import tempfile
        try:
            from mock_board import mock_i2c, mock_power_cut
        except ImportError:
            say("--mock needs examples/mock_board.py and tests/sim.py: run it from a copy of the UPS_HAT repository")
            return 2
        i2c = mock_i2c()
        folder = tempfile.mkdtemp(prefix="ups-logger-")
        args.log, args.state = os.path.join(folder, "power.csv"), None
        args.interval, args.polls = 0, args.polls or 8
    else:
        i2c = None                                    # /dev/i2c-1
        for path in (args.log, args.state):
            os.makedirs(os.path.dirname(path), exist_ok=True)

    # 1. Open the board ------------------------------------------------------------------------
    try:
        ups = UPS(i2c, cells_parallel=2 if args.pack == "quad" else 1, cell_capacity_mah=args.cell_mah,
                  state_file=args.state, pi_monitor=not args.mock)
    except ValueError as e:
        say("Configuration error: %s" % e)
        return 2
    except OSError as e:
        say("I2C error: %s" % e)
        return 1
    except UPSError as e:
        say("UPS HAT+ error: %s" % e)
        return 1

    # 2. React to faults as they appear and clear ----------------------------------------------
    ups.on_fault(lambda f: say("FAULT   %s" % f))
    ups.on_clear(lambda f: say("CLEARED %s" % f.code))

    # 3. Open the CSV log ----------------------------------------------------------------------
    new = not os.path.exists(args.log)
    log_file = open(args.log, "a", newline="")
    log = csv.writer(log_file)
    if new:
        log.writerow(FIELDS)

    def stop(signum=None, frame=None):
        ups.save_state(clean=True)                    # systemd stops the program during every shutdown
        log_file.close()
        say("Stopped")
        sys.exit(0)

    signal.signal(signal.SIGTERM, stop)

    # 4. Poll, log and act ---------------------------------------------------------------------
    say("Logging to %s every %.0f s" % (args.log, args.interval))
    on_battery = None
    n = 0
    try:
        while args.polls is None or n < args.polls:
            if args.mock:
                mock_power_cut(i2c, n)
            s = ups.poll()
            if not s.charger_ok:
                say("The board is not answering: check that the UPS HAT+ is seated on the header")
            elif s.on_battery != on_battery:
                if s.on_battery:
                    say("Mains lost: running on the pack (%s %% charge, %s h left)"
                        % ("--" if s.soc is None else "%.0f" % s.soc,
                           "--" if s.time_to_empty_h is None else "%.1f" % s.time_to_empty_h))
                elif on_battery is not None:
                    say("Mains back: running on the adapter")
                on_battery = s.on_battery

            log.writerow([time.strftime("%Y-%m-%d %H:%M:%S"), "battery" if s.on_battery else "mains",
                          s.vbat, s.ibat, s.soc, s.time_to_empty_h, round(s.input_power, 2),
                          round(s.output_power, 2), " ".join(s.fault_codes())])
            log_file.flush()

            if s.should_shutdown:
                say("Battery low (%.2f V): shutting down" % s.vbat)
                ups.save_state()
                if args.mock or args.no_shutdown:
                    say("(--%s: not shutting down)" % ("mock" if args.mock else "no-shutdown"))
                    break
                open(LOWBATT_FLAG, "w").close()
                subprocess.call(["systemctl", "poweroff"])
                break
            n += 1
            time.sleep(args.interval)
    except KeyboardInterrupt:
        pass
    ups.save_state(clean=True)
    log_file.close()
    if args.mock:
        say("Log written to %s" % args.log)
    return 0


if __name__ == "__main__":
    sys.exit(main())
