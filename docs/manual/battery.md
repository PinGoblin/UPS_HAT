# Battery requirements

The PinGoblin UPS HAT+ takes any 2S lithium-ion pack that meets these requirements. The PinGoblin UPS Pack meets all of them and is officially supported: See the [PinGoblin UPS Pack DUAL](../pack-dual/index.md) and [PinGoblin UPS Pack QUAD](../pack-quad/index.md) manuals for choosing and fitting cells.

| Requirement | Detail |
| --- | --- |
| Chemistry | Lithium-ion, 2 cells in series (2S): 7.2 V nominal, 8.4 V fully charged. |
| Protection | The pack must have its own protection circuit: Over-charge, over-discharge, over-current and short circuit. The board has no cell protection. |
| Connector | XT30 plug, wired + to pad 2 of J3. |
| Discharge rating | 5 A continuous or more, for the board's full 5 A output. |
| Capacity | 1.5 A charge current suits packs of 3,000 mAh or more (`--pack dual`); 2.0 A suits packs of 6,000 mAh or more (`--pack quad`). |

!!! danger "Wrong packs"
    **Do not connect a LiFePO4 (3.2 V per cell) pack: The board over-charges it.** **Do not connect a pack wired backwards: The board has no reverse-polarity protection, and the pack damages it.**

## Runtime

Cells in series add their voltage; cells in parallel add their capacity. A 2S pack of two 3,000 mAh cells is 3.0 Ah at 7.2 V; a 2S2P pack of four is 6.0 Ah.

| Pack capacity | Usable energy (8.2 V charge) | Runtime at 6 W (Pi 5, typical) | Runtime at 15 W (heavy load) | Charge current and time |
| --- | --- | --- | --- | --- |
| 3.0 Ah | 19.5 Wh | 2.7 h | 1.1 h | 1.5 A, 2.5 h |
| 6.0 Ah | 39 Wh | 5.5 h | 2.2 h | 2.0 A, 3.5 h |

Usable energy uses the software's 8.2 V charge voltage, which stores 10 % less than charging to 8.4 V but extends cell life. Runtimes assume 85 % conversion efficiency and end at the 5 % shutdown.

**To estimate the runtime for your own load:**

Runtime (h) = 7.2 V × capacity (Ah) × 0.85 ÷ Pi load (W)

For example, a 3.0 Ah pack running a Pi 5 that draws 6 W: 7.2 × 3.0 × 0.85 ÷ 6 = 3.1 h. The software shuts the Pi down at 5 % charge, and the 8.2 V charge stores 10 % less, so plan on 2.7 h.
