# Specifications

| Parameter | Value |
| --- | --- |
| Input connector | USB-C, power only |
| Adapter required | USB-C PD, 9 V or 15 V at 3 A (see [Power sources](power-sources.md)) |
| Input voltage | 5 V, 9 V or 15 V (USB-C PD), up to 3 A |
| Input current limit | 3 A, 1.5 A or 0.5 A, set by the software to suit the adapter; 2.82 A hardware limit |
| Battery | 2S lithium-ion pack with its own protection circuit and an XT30 plug. Officially supported: PinGoblin UPS Pack DUAL and QUAD |
| Battery connector | XT30 male, vertical (J3) |
| Battery voltage range | 6.0–8.4 V (7.2 V nominal) |
| Charge current | 1.5 A (`--pack dual`) or 2.0 A (`--pack quad`), set by the software; 1.0 A before the software first runs |
| Charge voltage | 8.2 V (4.1 V per cell), set by the software; 8.4 V (4.2 V per cell) before the software first runs |
| Output voltage | 5.1 V at the header |
| Continuous output current | 5 A |
| Output current limit | 7–10 A |
| Low-battery shutdown | Software: 5 % charge. Hardware output cut-off: 5.6 V pack (2.8 V per cell), on again above 6.1 V |
| I²C bus to the Pi | I2C1, header pins 3 (SDA) and 5 (SCL) |
| I²C addresses | 0x6B battery charger and monitor; 0x28 USB-C PD controller |
| HAT+ ID EEPROM | 0x50 on the ID bus (header pins 27 and 28) |
| Size | 85 × 56 mm (Raspberry Pi HAT+) |
