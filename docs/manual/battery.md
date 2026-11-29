# Battery requirements

Use the PinGoblin UPS Pack with your own cells, or a ready-made 2S pack that has its own protection circuit. The PinGoblin UPS HAT+ itself has no cell protection.

## Cells for the PinGoblin UPS Pack

| Requirement | Detail |
| --- | --- |
| Type | 18650 lithium-ion, 3.6–3.7 V nominal, 4.2 V fully charged. Unprotected, flat or button top: Protected cells are usually too long for the holders, and the pack board provides the protection. |
| Number | 2 cells for the DUAL pack (2S1P), 4 for the QUAD pack (2S2P). |
| Matching | Every cell the same make, model, capacity and age, charged to within 0.1 V of each other before fitting. |
| Continuous discharge rating | 5 A per cell or more for the DUAL pack, 3 A per cell or more for the QUAD pack. Check the continuous rating, not the peak. |
| Recommended cell | Samsung INR18650-25R or 25RM: 2,500 mAh, 20 A continuous. |

!!! danger "Wrong cells"
    **Do not use LiFePO4 (3.2 V) cells: The board over-charges them.** Do not mix cells of different makes, capacities or ages: On the QUAD pack, cells at different voltages pass a large current between them the moment they are fitted.

**Lower-rated cells:** Cells rated below 5 A still work in the DUAL pack, but limit its output: 2.6 A cells give 2.7 A at 5 V, enough for a Pi 5 without power-hungry USB devices. For USB drives or an SSD, use the QUAD pack.

## Other packs

Any 2S lithium-ion pack (8.4 V full) with a built-in protection circuit and an XT30 plug wired + to pad 2. Install the software with `--pack quad` for a pack of 4 cells or more, so the charge current suits it (see [Installation](installation.md)).

## Pack capacity and runtime

Cells in series add their voltage; cells in parallel add their capacity. Both packs are 2S, so a DUAL pack has one cell's capacity at 7.2 V, and a QUAD pack has two cells' capacity.

Runtimes and charge times are final figures after prototype testing.

| Pack | Example cells | Capacity | Usable energy (8.2 V charge) | Current per cell at 5 A output | Runtime at 6 W (Pi 5, typical) | Runtime at 15 W (heavy load) | Charge current and time |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DUAL (2S1P) | 2 × 18650, 3,000 mAh | 3.0 Ah | 19.5 Wh | 4.7 A | 2.7 h | 1.1 h | 1.5 A, 2.5 h |
| QUAD (2S2P) | 4 × 18650, 3,000 mAh | 6.0 Ah | 39 Wh | 2.4 A | 5.5 h | 2.2 h | 2.0 A, 3.5 h |

Usable energy uses the software's 8.2 V charge voltage, which stores 10 % less than charging to 8.4 V but extends cell life. Runtimes assume 85 % conversion efficiency and end at the 5 % shutdown.

**To estimate the runtime for your own load:**

Runtime (h) = 7.2 V × capacity (Ah) × 0.85 ÷ Pi load (W)

For example, a 3,000 mAh DUAL pack running a Pi 5 that draws 6 W: 7.2 × 3.0 × 0.85 ÷ 6 = 3.1 h. The software shuts the Pi down at 5 % charge, and the 8.2 V charge stores 10 % less, so plan on 2.7 h.
