# Key features

| Feature | Detail |
| --- | --- |
| Output | 5.1 V, 5 A continuous to the Pi through the 40-pin header: Enough for a Raspberry Pi 5 under full load. |
| USB-C input | USB Power Delivery: 5 V, 9 V or 15 V at up to 3 A (45 W), so the board runs the Pi and charges the battery at the same time. |
| Switchover | When the input power is removed, the battery takes over with no interruption to the Pi. |
| Battery | Any 2S lithium-ion pack with its own protection circuit and an XT30 plug, connected to J3. Officially supported: PinGoblin UPS Pack DUAL and QUAD. |
| Charging | To 8.2 V (4.1 V per cell) once the software is installed, which extends cell life compared with charging to 4.2 V per cell. Charge current 1.5 A or 2.0 A to suit the pack. Charger safety timer and temperature regulation built in. |
| Low-battery cut-off | The output switches off at 2.8 V per cell, so the cells are not deeply discharged even if the Pi's software is not running. |
| Ship mode | After a shutdown on battery, the board disconnects the battery. Battery drain: 11 µA. |
| Output current limit | 7–10 A in the 5.1 V converter. |
| Battery monitoring | Battery voltage and current, input voltage and current, system voltage and charger status, all read by the Pi over I²C. |
| Safe shutdown | The `ups-hat` service shuts the Pi down at 5 % charge, then switches the board off. It installs from GitHub with pip. |
| Back-feed protection | The board's output cannot be driven backwards if a supply is also plugged into the Pi's own USB-C port. |
| HAT+ ID EEPROM | The Pi identifies the board automatically. |
