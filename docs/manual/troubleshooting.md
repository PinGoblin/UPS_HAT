# Troubleshooting

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Nothing happens when the pack is plugged in | The pack switch is OFF; the pack is new, or was just switched back ON, and has not yet had USB-C power; or its protection switched it off after a deep discharge | Switch the pack ON and plug in the USB-C adapter: It wakes the board and the pack, and charges the pack. After a shutdown on battery, press SW1 briefly. |
| The board runs from the adapter but never from the battery | The pack is switched off, a cell is missing or reversed, the pack is over-discharged, or its temperature cut-off is active | Unplug the adapter and the pack. Check the pack switch and the direction of each cell. Let a hot pack cool, then reconnect it and charge for at least 30 minutes. |
| PWR LED off on battery, but on with the adapter | The cells are flat, or the pack's over-discharge protection has switched it off | Charge with the adapter connected for at least 30 minutes. If it still does not run on battery, measure each cell and replace any cell below 2.0 V. |
| The battery does not charge at all | A cell is above 4.25 V, so the pack blocks charging; or a cell is dead | Measure each cell. Replace a dead or mismatched cell with a new cell that matches the other. |
| The pack switches off by itself | Temperature cut-off at 59 °C | Let it cool, then connect the adapter to bring it back. Improve the ventilation around the pack, and keep it out of the sun and away from the board's hot parts. |
| CHG LED blinking, battery not charging | Charge fault, such as the charge timer expiring or a cell over-voltage | Unplug and reconnect the adapter. If it continues, measure each cell and replace mismatched cells. |
| `i2cdetect -y 1` does not show `6b` or `28` | I²C is not enabled, or the board is not seated correctly | Enable I²C with `sudo raspi-config` and restart. Check that the header is not offset by a pin. |
| The `ups-hat` log shows `No such file or directory: /dev/i2c-1` | I²C is not enabled | Enable I²C with `sudo raspi-config` and restart. |
| The `ups-hat` log shows `Remote I/O error` | The board was off, or another device is holding the bus | Check that the PWR LED is on. Remove other I²C HATs and try again. |
| The battery current reads 0 A, or there are no readings | The `ups-hat` service is not running | Install it with `sudo ups-hat install --pack dual --cell-mah 3000` (see [Installation](installation.md)). |
| Charging at 8.4 V or 1 A after unplugging the pack | Disconnecting the pack resets the charger to its own defaults | No fix needed: The service re-applies its settings within 60 s. |
| The charge % is wrong after fitting new cells | The estimate recalibrates at the next full charge | Charge fully once with the adapter connected. Check that the pack type and cell capacity match your pack: Run `sudo ups-hat install` with the right values. |
| The runtime is much shorter than expected | The cells are mismatched or worn, so the weaker cell reaches its cut-off first | Replace all the cells together with new matched cells. |
| The Pi 5 shows a low-power or USB current warning | The Pi cannot detect a 5 A supply through the header | Add `usb_max_current_enable=1` and `PSU_MAX_CURRENT=5000` (see [Installation](installation.md)). |
| The Pi restarts or freezes under heavy load on battery | The cells are nearly empty, or not rated for the load current | Charge the cells. Use cells with a higher discharge rating, or change to the QUAD pack. |
| Charging is slow, or the battery drains on mains | The adapter is 5 V only, or under 27 W | Use a USB-C PD adapter of 27 W or more that offers 9 V or 15 V. |
| The board stays on after `sudo poweroff` | The adapter is connected (by design), or the shutdown hook is not installed | On mains, unplug the adapter. Otherwise run `sudo ups-hat install` (see [Installation](installation.md)). |
| The Pi does not restart when mains returns | The Pi halted on mains and is waiting for its power button | Press the Pi's power button, or disconnect and reconnect the adapter. |
| The board still never runs from the pack after charging, and every cell measures above 3.0 V | The pack's 10 A fuse has blown after a short circuit | The pack fuse is soldered to the pack board and is not user-serviceable. Contact PinGoblin support. |

If the problem continues, note the version number printed on the board and the output of `i2cdetect -y 1` and `journalctl -u ups-hat -n 50`, then contact PinGoblin support.
