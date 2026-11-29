# Specifications

| Parameter | Value |
| --- | --- |
| Cells | 4 × 18650 lithium-ion (2S2P), not included |
| Pack voltage | 5.6–8.4 V (7.2 V nominal) |
| Capacity | 6.0 Ah (43.2 Wh) with 3,000 mAh cells |
| Recommended charge | CC/CV, 8.2–8.4 V, 4 A or less. PinGoblin UPS HAT+: 8.2 V at 2.0 A |
| Continuous discharge current | 5 A |
| Output | XT30 female plug on a 150 mm, 18 AWG lead (+ red, − black) |
| Cell over-charge / over-discharge cut-off | 4.25 V / 2.80 V per cell |
| Over-current cut-off | 9–17 A discharge; 10 A charge; short circuit off within 0.4 ms |
| Fuse | 10 A, fast-acting, at the cells; soldered, not user-serviceable |
| Balancing | On above 4.20 V per cell, off below 4.19 V; 35 mA |
| Temperature cut-off | Off at 58.7–62.1 °C (60.4 °C typical); on again at 54.2–57.2 °C (55.7 °C typical) |
| Self-drain | Switch ON: 0.56 mA. Switch OFF: 0.3 mA |
| Operating and charging temperature | 0–45 °C; no cold-charging limit |
| Storage temperature | −20 °C to 45 °C up to a month; 10–25 °C long term |
| Size | 135 × 97 mm; height 21 mm with cells fitted; 4 × M2.5 mounting holes |

## Board layout

| Item | What it does |
| --- | --- |
| Cell holders BT1 to BT4 | Hold the cells. The + end of each holder is marked; the holders face opposite ways |
| SW1 | ON connects the output and runs the temperature monitor; OFF disconnects the output |
| Output lead | XT30 female plug |
| F1 | 10 A fuse, not user-serviceable |
| RT1 and RT2 | Temperature sensors, under the heat pads between the cells |

## Test points

| Measure between | Reads |
| --- | --- |
| B_MID and B− | Cell 1 pair |
| B+ and B_MID | Cell 2 pair |
| B+ and B− | The cells together, before the protection |
| P+ and P− | The pack output, after the protection and the fuse |

If the cells read normally but the output reads 0 V, the protection, the temperature cut-off or the switch is holding the pack off.
