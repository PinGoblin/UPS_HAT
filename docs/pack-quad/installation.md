# Installation

**Minimum connections:** 4 matched cells in the holders **(Required)**, and the XT30 plug in the PinGoblin UPS HAT+ J3 or a 2S charger **(Required)**.

## 1. Fit the cells

1. Switch the pack OFF and disconnect it.
2. Check every cell (see [Cell requirements](cells.md)): Between 3.0 V and 4.2 V. Cells in the same pair (BT1 and BT3, BT2 and BT4) must be within 0.1 V of each other.
3. Check that each heat pad stands on its temperature sensor between the holders.
4. Fit cell 1 in BT1, then its partner in BT3, matching the + marks.
5. Fit cell 2 in BT2, then its partner in BT4. BT2 and BT4 face the other way.
6. Switch the pack ON. The XT30 plug reads the pack voltage, 6.0–8.4 V. If it reads 0 V, see [Troubleshooting](troubleshooting.md).

!!! danger "Matching cells"
    **Cells in the same pair must be within 0.1 V of each other before fitting.** Paired cells are joined directly: When the second cell goes in, current flows between them at once, 5 A for a 0.3 V difference.

## 2. Connect it to the PinGoblin UPS HAT+

1. Plug the XT30 plug into J3 on the PinGoblin UPS HAT+.
2. When you install the PinGoblin UPS HAT+ software, choose this pack:

    ```bash
    sudo ups-hat install --pack quad --cell-mah 3000
    ```

    Change `3000` to the capacity printed on one cell. The PinGoblin UPS HAT+ then charges the pack to 8.2 V at 2.0 A.

3. Give the pack a full first charge. The balancer levels the cells and the charge gauge gets a full reference point.

## Other equipment

The pack powers any equipment that works from 5.6–8.4 V, draws 5 A or less continuously, and needs no battery temperature or data wire.

To charge it without the PinGoblin UPS HAT+, use a 2S lithium-ion CC/CV charger set to 8.2–8.4 V and 4 A or less, with the pack switched ON. Do not use a LiFePO4, lead-acid or NiMH charger. A balance plug is not needed: The pack balances itself.

## Replacing cells

Switch the pack OFF, disconnect it, remove all the cells and fit a full new matched set. Do not mix new cells with old ones.
