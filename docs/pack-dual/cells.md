# Cell requirements

| Requirement | Detail |
| --- | --- |
| Size and chemistry | 18650 lithium-ion, NMC or NCA: 3.6–3.7 V nominal, 4.2 V full |
| Type | Unprotected, flat or button top, 65 mm long. Protected cells (67–70 mm) may not fit the holders |
| Discharge rating | 5 A or more continuous. Check the continuous rating, not the peak |
| Matching | All 2 cells the same make, model, capacity and age, bought together |
| Source | A reputable maker and supplier: Counterfeit and rewrapped cells often overstate their capacity |

**Recommended cell:** Samsung INR18650-25R or 25RM (2,500 mAh, 20 A continuous, unprotected flat top).

**Lower-rated cells:** Each cell carries the full pack current, so cells rated below 5 A limit the output: 2.6 A cells give 2.7 A at the UPS HAT+ 5 V output. That covers a Raspberry Pi 5 without power-hungry USB devices. For USB drives or an SSD, use 5 A cells or the PinGoblin UPS Pack QUAD.

!!! danger "Wrong cells"
    **Do not use LiFePO4 (3.2 V), lithium-titanate, primary, NiMH or alkaline cells in 18650 size.** The protection thresholds are set for lithium-ion NMC or NCA cells.

**Before fitting:** Use only cells between 3.0 V and 4.2 V. The two cells must be within 0.1 V of each other. The pack balances small differences, but slowly.
