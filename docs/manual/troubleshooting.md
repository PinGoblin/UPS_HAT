# Troubleshooting

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Nothing happens when the pack is plugged in | The pack is switched off; it has not yet had USB-C power; or its protection switched it off after a deep discharge | Switch the pack on and plug in the USB-C adapter: It wakes the board and the pack, and charges the pack. After a shutdown on battery, press SW1 briefly. |
| The board runs from the adapter but never from the battery | The pack is switched off, over-discharged or too hot, or has a fault | Check the pack against its own documentation. Let a hot pack cool, then reconnect it and charge for at least 30 minutes. |
| PWR LED off on battery, but on with the adapter | The pack is flat, or its over-discharge protection has switched it off | Charge with the adapter connected for at least 30 minutes. If it still does not run on battery, see the pack's documentation. |
| The battery does not charge at all | The pack's protection is blocking charging, or the pack has a fault | Run `ups-hat status` and check the faults. Then see the pack's documentation. |
| The pack switches off by itself | The pack's own protection, for example a temperature cut-off | Let it cool, then connect the adapter to bring it back. Improve the ventilation around the pack, and keep it out of the sun and away from the board's hot parts. |
| CHG LED blinking, battery not charging | Charge fault, such as the charge timer expiring or a pack over-voltage | Unplug and reconnect the adapter. If it continues, run `ups-hat status` and follow the advice for each fault. |
| `i2cdetect -y 1` does not show `6b` or `28` | I²C is not enabled, or the board is not seated correctly | Enable I²C with `sudo raspi-config` and restart. Check that the header is not offset by a pin. |
| The `ups-hat` log shows `No such file or directory: /dev/i2c-1` | I²C is not enabled | Enable I²C with `sudo raspi-config` and restart. |
| The `ups-hat` log shows `Remote I/O error` | The board was off, or another device is holding the bus | Check that the PWR LED is on. Remove other I²C HATs and try again. |
| The battery current reads 0 A, or there are no readings | The `ups-hat` service is not running | Install it with `sudo ups-hat install --pack dual --cell-mah 3000` (see [Installation](installation.md)). |
| Charging at 8.4 V or 1 A after unplugging the pack | Disconnecting the pack resets the charger to its own defaults | No fix needed: The service re-applies its settings within 60 s. |
| The charge % is wrong after changing the pack | The estimate recalibrates at the next full charge | Charge fully once with the adapter connected. Check that the pack type and cell capacity match your pack: Run `sudo ups-hat install` with the right values. |
| The runtime is much shorter than expected | The pack is worn, or its cells are mismatched | Check the pack against its own documentation, or replace it. |
| The Pi 5 shows a low-power or USB current warning | The Pi cannot detect a 5 A supply through the header | Add `usb_max_current_enable=1` and `PSU_MAX_CURRENT=5000` (see [Installation](installation.md)). |
| The Pi restarts or freezes under heavy load on battery | The pack is nearly empty, or not rated for the load current | Charge the pack. Use a pack rated for 5 A continuous discharge or more (see [Battery requirements](battery.md)). |
| Charging is slow, or the battery drains on mains | The adapter is 5 V only, or under 27 W | Use a USB-C PD adapter of 27 W or more that offers 9 V or 15 V. |
| The board stays on after `sudo poweroff` | The adapter is connected (by design), or the shutdown hook is not installed | On mains, unplug the adapter. Otherwise run `sudo ups-hat install` (see [Installation](installation.md)). |
| The Pi does not restart when mains returns | The Pi halted on mains and is waiting for its power button | Press the Pi's power button, or disconnect and reconnect the adapter. |

If the problem continues, note the version number printed on the board and the output of `i2cdetect -y 1` and `journalctl -u ups-hat -n 50`, then contact PinGoblin support.
