"""Simulated PinGoblin UPS HAT+ for running the examples without hardware (--mock).

Uses the register-level simulator in tests/sim.py, so run the examples from a copy of
the repository. The simulated board is on mains power, charging a DUAL pack at 7.8 V
with a 15 V USB PD contract. Runs on CPython and MicroPython.
"""
import sys

try:
    _here = __file__.rsplit("/", 1)[0] if "/" in __file__ else "."
except NameError:                                   # frozen or pasted on a board
    _here = "."
sys.path.append(_here + "/../tests")

try:
    from sim import FakeI2C  # type: ignore
except ImportError:
    raise SystemExit("--mock needs tests/sim.py: run the example from a copy of the "
                     "UPS_HAT repository, for example python3 examples/pi_status.py --mock")


def mock_i2c():
    """Return a simulated I²C bus holding a working BQ25798 and STUSB4500."""
    bus = FakeI2C()
    bus.bq.set_status(vbus=True, pg=True, chg=3)
    for k, v in (("vbus", 15000), ("ibus", 900), ("vbat", 7800), ("ibat", 1000), ("vsys", 7900)):
        bus.bq.adc[k] = v & 0xFFFF
    bus.stusb.set_attached(True)
    bus.stusb.set_contract(3, 3.0)
    return bus


def mock_power_cut(bus, n):
    """Script a power cut on the simulated board, one step per poll.

    Polls 0-2: on mains, charging. Polls 3-5: mains lost, running on the pack.
    Poll 6 onwards: the pack is nearly flat (6.1 V under load).
    """
    def adc(**mv):
        for k, v in mv.items():
            bus.bq.adc[k] = int(v) & 0xFFFF
    if n < 3:
        bus.bq.set_status(vbus=True, pg=True, chg=3)
        bus.stusb.set_attached(True)
        adc(vbus=15000, ibus=900, vbat=7800, ibat=1000, vsys=7900)
    else:
        bus.bq.set_status(vbus=False, pg=False, chg=0)
        bus.stusb.set_attached(False)
        adc(vbus=0, ibus=0, vbat=7400 if n < 6 else 6100, ibat=-1500, vsys=7350 if n < 6 else 6050)
