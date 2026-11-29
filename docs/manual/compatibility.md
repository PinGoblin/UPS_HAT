# Compatibility

The PinGoblin UPS HAT+ is designed for the Raspberry Pi 5 and works with any Raspberry Pi that has the standard 40-pin header.

| Raspberry Pi model | Supported | Notes |
| --- | --- | --- |
| Raspberry Pi 5 (all memory sizes) | ✓ | Full 5 A output. The Pi reads the HAT+ ID automatically. |
| Raspberry Pi 4 Model B | ✓ | Power and battery monitoring work. Older firmware may not read the HAT+ ID; this does not affect operation. |
| Raspberry Pi 3 Model B / B+ | ✓ | As for the Pi 4. |
| Raspberry Pi Zero 2 W / Zero W | ✓ | The board is larger than a Zero and overhangs it. |
| Raspberry Pi 400 / 500, Compute Modules | ✗ | No standard 40-pin HAT header. |

**Operating system:** Raspberry Pi OS Bookworm or later.

## Header pins used

| Pin | Signal | Use | Load on the Pi |
| --- | --- | --- | --- |
| 2, 4 | 5 V | The board supplies the Pi | – (the board is the source, up to 5 A) |
| 1, 17 | 3.3 V | The ID EEPROM and its pull-up resistors | 3 mA maximum |
| 3, 5 | I2C1 SDA, SCL | Charger (0x6B) and USB-C controller (0x28) | Uses the Pi's own pull-ups |
| 27, 28 | ID_SD, ID_SC | HAT+ ID EEPROM (0x50) | Pull-ups on the board, to 3.3 V |
| 18 | GPIO24 | EEPROM write-protect, held high by a 1 kΩ resistor | 3.3 mA, only while the Pi drives it low |
| 6, 9, 14, 20, 25, 30, 34, 39 | GND | Ground | – |

Every signal is at 3.3 V, the Pi's GPIO voltage. The board uses no other pins.

**Other HATs:** A HAT that uses I2C1 can share the bus, as long as it does not use address 0x28 or 0x6B. Do not fit a HAT that powers the Pi through the header 5 V pins.

**Cases and coolers:** The Raspberry Pi Active Cooler and most low-profile heatsinks fit underneath when the board is on 16 mm standoffs. Check the clearance before tightening the screws.
