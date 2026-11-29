# Board overview

Power flows one way: USB-C input → charger → system rail (shared with the battery) → 5.1 V converter → back-feed blocker → Pi header. When the USB-C power is removed, the battery feeds the system rail instead, with no gap in the output.

![PinGoblin UPS HAT+ top view with labelled connectors, controls and key components](images/ups-hat-top.png)

*The 40-pin header J2 is fitted underneath; only its pins show on top. The battery protection is on the PinGoblin UPS Pack, not on the HAT.*

## Connectors, controls and indicators

| Label | Item | What it does |
| --- | --- | --- |
| J1 | USB-C input **(Required)** | Connect the USB-C PD adapter here. Power only, no data. |
| J2 | 40-pin header **(Required)** | Connects to the Raspberry Pi. Supplies 5.1 V and carries I²C. |
| J3 | Battery connector, XT30 male **(Required)** for battery backup | Takes the pack's XT30 plug: Pad 1 GND (−), pad 2 battery (+). |
| SW1 | Power button, marked QON | Press briefly: Wakes the board from ship mode. Hold for 12 s: Resets power to the Pi. |
| D2 | Green LED, marked CHG | On: Charging. Off: Charge complete, or no input. Blinking: Charge fault. |
| D3 | Green LED, marked PWR | On: The 5.1 V output to the Pi is on. |
| VBUS, PMID, SYS, BAT, 5V1, GND, EE_WP | Test pads | For service measurements only. |

!!! danger "Third-party packs on J3"
    **The board has no reverse-polarity protection. A pack wired backwards damages it.** The PinGoblin UPS Pack's XT30 plug fits only one way round. For any other pack, check that its XT30 plug is wired + to pad 2 before connecting it.

To unplug the pack, pull on the XT30 plug, not the lead.

## PinGoblin UPS Pack

| Label | Item | What it does |
| --- | --- | --- |
| SW1 | On/off slide switch | OFF switches the pack output off completely, for storage and transport. After switching ON, the output returns the next time the HAT has USB-C power. |
| BT1, BT2 (DUAL); BT1–BT4 (QUAD) | 18650 holders | BT1 (and BT3) is cell 1; BT2 (and BT4) is cell 2. BT2 and BT4 face the other way: Follow the + marks. |
| J1 | Lead pads | The 18 AWG lead to the XT30 plug: Pad 1 P− (black), pad 2 P+ (red). |
| RT1 (and RT2 on the QUAD) | Temperature sensors | Under the gap pads between the holders; they switch the pack off at 59 °C. |
| F1 | 10 A fuse | Soldered to the board and not user-serviceable. If it blows, contact PinGoblin support. |
| TP1–TP5 | Test pads | For service measurements only. |

## Key components

| Function | Part |
| --- | --- |
| USB-C PD controller | ST STUSB4500 |
| Battery charger and monitor, ship mode | TI BQ25798 |
| Ship switch | MOSFET Q6, controlled by the charger |
| 5.1 V converter | TI TPS54620 |
| Back-feed blocker | Diodes AP74700 with a MOSFET |
| HAT+ ID EEPROM | onsemi CAT24C32 |
| Surge and ESD protection | SMAJ16A, PESD24VS2, PESD5V0X2 |
| Battery protector (pack) | HYCON HY2120 with two MOSFETs |
| Cell balancers (pack) | HYCON HY2213, one per cell |
| Temperature cut-off (pack) | LM393 comparator with NTC sensors |
