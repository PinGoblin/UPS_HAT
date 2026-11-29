# Glossary

| Term | Meaning |
| --- | --- |
| 2S | 2 lithium-ion cells in series: 7.2 V nominal, 8.4 V full |
| 2S1P, 2S2P | 2 cells in series, with 1 or 2 cells in parallel at each position: 2 or 4 cells in total |
| Adapter | The USB-C power supply plugged into J1 |
| Back-feed | Current flowing backwards into the board from another supply, such as one plugged into the Pi's own USB-C port. The board blocks it |
| Charge (%) | How full the battery pack is, estimated by the `ups-hat` service |
| Charge voltage | The voltage the board charges the pack to: 8.2 V with the software installed |
| HAT+ | The Raspberry Pi standard for add-on boards that sit on the 40-pin header and identify themselves to the Pi |
| I²C | The 2-wire bus the Pi uses to read and control the board (header pins 3 and 5) |
| ID EEPROM | The memory chip that tells the Pi which board is fitted |
| Input current limit | The highest current the board draws from the adapter, set to suit the adapter |
| LiFePO4 | Lithium iron phosphate: A 3.2 V-per-cell chemistry that the board does not support |
| mAh, Ah | Capacity: The charge a cell or pack holds |
| PD (USB Power Delivery) | The USB-C standard that lets the board ask the adapter for 9 V or 15 V |
| PD contract | The voltage and current the adapter and the board agree on, for example 9 V at 3 A |
| PinGoblin UPS Pack | The officially supported battery packs: DUAL (2 cells) and QUAD (4 cells), each with its own manual |
| Protection circuit | The circuit in a battery pack that switches it off on over-charge, over-discharge, over-current or a short circuit |
| Service (`ups-hat`) | The program that runs on the Pi, watches the battery and shuts the Pi down at low battery |
| Ship mode | The board's off state: It disconnects the battery and draws 11 µA. Press SW1 or plug in the adapter to wake it |
| Shutdown hook | Part of the software that switches the board off at the end of a shutdown on battery |
| UPS | Uninterruptible power supply: It keeps the Pi running when mains power fails |
| Wh | Energy: Capacity (Ah) × voltage (V) |
| XT30 | The 2-pin battery connector, J3 |
