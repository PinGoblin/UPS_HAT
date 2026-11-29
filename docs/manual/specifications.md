# Specifications

Figures marked † are final figures after prototype testing.

| Parameter | Value |
| --- | --- |
| Input connector | USB-C, power only |
| Adapter required | USB-C PD, 9 V or 15 V at 3 A (see [Power sources](power-sources.md)) |
| Input voltage | 5 V, 9 V or 15 V (USB-C PD), up to 3 A |
| Input current limit | 3 A, 1.5 A or 0.5 A, set by the software to suit the adapter; 2.82 A hardware limit |
| Battery | PinGoblin UPS Pack: DUAL (2 × 18650, 2S1P) or QUAD (4 × 18650, 2S2P); or any protected 2S lithium-ion pack with an XT30 plug |
| Battery connector | XT30: J3 on the board (male, vertical); the pack has an XT30 female plug on an 18 AWG lead |
| Battery voltage range | 6.0–8.4 V (7.2 V nominal) |
| Charge current | 1.5 A (DUAL) or 2.0 A (QUAD), set by the software; 1.0 A before the software first runs |
| Charge voltage | 8.2 V (4.1 V per cell), set by the software; 8.4 V (4.2 V per cell) before the software first runs |
| Cell over-charge / over-discharge cut-off | 4.25 V / 2.80 V per cell (pack board) |
| Pack over-current cut-off | 8 A minimum † discharge; short circuit cut off within 400 µs; 10 A fuse (pack board) |
| Cell balancing | Above 4.20 V per cell: 15 mA (DUAL) or 35 mA (QUAD) † |
| Pack temperature cut-off | Off at 59 °C, back on below 56 °C; no cold-charging limit |
| Output voltage | 5.1 V at the header |
| Continuous output current | 5 A |
| Output current limit | 7–10 A |
| Low-battery shutdown | Software: 5 % charge. Hardware output cut-off: 5.6 V pack (2.8 V per cell), on again above 6.1 V |
| I²C bus to the Pi | I2C1, header pins 3 (SDA) and 5 (SCL) |
| I²C addresses | 0x6B battery charger and monitor; 0x28 USB-C PD controller |
| HAT+ ID EEPROM | 0x50 on the ID bus (header pins 27 and 28) |
| Size | Board: 85 × 56 mm (Raspberry Pi HAT+). Pack: DUAL 135 × 49 mm, QUAD 135 × 97 mm |
