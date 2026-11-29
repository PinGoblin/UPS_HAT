# Key features

| Feature | Detail |
| --- | --- |
| Output | 5.1 V, 5 A continuous to the Pi through the 40-pin header: Enough for a Raspberry Pi 5 under full load. |
| USB-C input | USB Power Delivery: 5 V, 9 V or 15 V at up to 3 A (45 W), so the board runs the Pi and charges the battery at the same time. |
| Switchover | When the input power is removed, the battery takes over with no interruption to the Pi. |
| Battery | The PinGoblin UPS Pack holds two 18650 cells (DUAL, 2S1P) or four (QUAD, 2S2P) and plugs into the board's XT30 connector. Any protected 2S lithium-ion pack with an XT30 plug also works. |
| Battery protection on the pack | Per-cell over-charge cut-off at 4.25 V and over-discharge cut-off at 2.80 V. Over-current cut-off at 8 A minimum (final figure after prototype testing), short-circuit cut-off, and a 10 A fuse. |
| Pack temperature cut-off | The pack switches itself off at 59 °C and back on below 56 °C. |
| Cell balancing | A cell above 4.20 V is bled down, so the cells stay matched. |
| Pack switch | Turns the pack off completely for storage and transport. |
| Charging | To 8.2 V (4.1 V per cell) once the software is installed, which extends cell life compared with charging to 4.2 V per cell. Charger safety timer and temperature regulation built in. |
| Low-battery cut-off on the board | The output switches off at 2.8 V per cell, so the cells are not deeply discharged even if the Pi's software is not running. |
| Ship mode | After a shutdown on battery, the board disconnects the battery. Battery drain: 11 µA (final figure after prototype testing). |
| Output current limit | 7–10 A in the 5.1 V converter, behind the pack's own over-current cut-off and fuse. |
| Battery monitoring | Battery voltage and current, input voltage and current, system voltage and charger status, all read by the Pi over I²C. |
| Safe shutdown | The `ups-hat` service shuts the Pi down at 5 % charge, then switches the board off. It installs from GitHub with pip. |
| Back-feed protection | The board's output cannot be driven backwards if a supply is also plugged into the Pi's own USB-C port. |
| HAT+ ID EEPROM | The Pi identifies the board automatically. |
| Cold charging | ✗ Not provided: Nothing stops charging below 0 °C. Keep the cells within the limits in [Important safety information](safety.md). |
