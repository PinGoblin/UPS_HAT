# Software

The `ups_hat` library and its `ups-hat` service do everything the PinGoblin UPS HAT+ needs from the Pi. They are installed in [Installation](installation.md). The [UPS HAT+ API](../api/index.md) section documents the library in full.

## What the service does

- Reads the charger every 2 s: Battery voltage and current, input voltage and current, system voltage and charger status.
- Sets up the charger at start-up: Watchdog off, charge voltage 8.2 V, the charge current for your pack, an input current limit that matches the USB-C adapter, and the short SW1 press that wakes the board.
- Tracks the remaining charge by counting the current into and out of the battery, and recalibrates it at every full charge.
- Writes faults, with advice, to the system journal (see [Fault codes](../api/faults.md)).
- On battery, shuts the Pi down at 5 % charge, or sooner if the battery voltage under load falls to 6.2 V.
- Switches the board off (ship mode) at the end of a shutdown on battery.

## Commands

| Command | What it does |
| --- | --- |
| `ups-hat status` | Prints a report: Readings, charge, adapter and faults. |
| `ups-hat watch` | Live report, refreshed every 2 s. Press Ctrl+C to stop. |
| `ups-hat faults` | Lists every fault code and what to do about it. |
| `systemctl status ups-hat` | Shows whether the service is running. |
| `journalctl -u ups-hat -f` | Shows faults and events as they happen. |
| `sudo ups-hat install --pack dual --cell-mah 3000` | Installs the service, or changes the pack settings. |
| `sudo ups-hat uninstall` | Removes the service and the shutdown hook. |

To update or remove the software, see [Installation](installation.md#change-update-or-remove-the-software).

## Your own program

To make your own program react to power cuts, for example to save its work before the Pi shuts down, start from the complete example in the API guide: [Complete example: Power logger](../api/guide/example.md).

## Settings stay in the charger

With its watchdog off, the charger keeps the service's settings even if the service stops. It returns to its own defaults (8.4 V, 1 A) only when the pack is disconnected, until the service next runs.
