# Power sources

**Use a USB-C PD adapter that offers 9 V or 15 V at 3 A (27 W or more).** A 15 V, 3 A (45 W) adapter runs the Pi at its full 5 A and charges the pack at the same time. The official Raspberry Pi 27 W USB-C power supply runs the board at 9 V, 3 A.

The Pi's 5.1 V supply is the same from every source; the source sets only how much power the Pi can draw.

## On the adapter

Power the adapter cannot cover comes from the pack, while the pack is connected and charged. All figures in this table are final figures after prototype testing.

| Adapter (USB-C contract) | Input current limit | Power for the Pi from the adapter | Pi current at 5.1 V | Result |
| --- | --- | --- | --- | --- |
| 15 V, 3 A PD (45 W) | 2.8 A | 25.5 W (output limit) | 5.0 A | ✓ Full load, with 12 W left to charge the pack |
| 9 V, 3 A PD (27 W) | 2.8 A | 22 W | 4.3 A | ✓ Covers normal Pi 5 use. Above 22 W the pack makes up the difference and slowly discharges |
| 5 V, 3 A (PD or USB-C 3 A) | 2.8 A | 11 W | 2.2 A | ✗ Not supported. Runs a lightly loaded Pi; heavier loads drain the pack |
| 5 V, USB-C 1.5 A | 1.5 A | 6 W | 1.2 A | ✗ Not supported. Most loads drain the pack |
| 5 V, no current advertised (plain USB) | 0.5 A | 2 W | 0.4 A | ✗ Not supported. The Pi runs from the pack until it is flat |

With the pack flat, switched off or tripped, nothing makes up a shortfall: If the Pi draws more than the adapter's figure, the 5.1 V output switches off. The software warns when the adapter offers less than 9 V, or when the pack discharges on mains.

## On battery

With no adapter, the Pi has the full 25.5 W (5 A) at every pack voltage down to the software shutdown. The pack current rises as the pack voltage falls. All figures in this table are final figures after prototype testing.

| Pack state | Pack voltage | Power for the Pi | Pack current at 5 A out | Current per cell, DUAL / QUAD |
| --- | --- | --- | --- | --- |
| Full (4.10 V per cell) | 8.2 V | 25.5 W | 3.4 A | 3.4 A / 1.7 A |
| Nominal (3.7 V per cell) | 7.4 V | 25.5 W | 3.7 A | 3.7 A / 1.9 A |
| Low (3.3 V per cell) | 6.6 V | 25.5 W | 4.2 A | 4.2 A / 2.1 A |
| Software shutdown (3.1 V per cell) | 6.2 V | 25.5 W | 4.5 A | 4.5 A / 2.3 A |

At a typical 8 W Pi 5 load, the pack supplies 1.1–1.5 A. Every figure stays below the pack's 8 A minimum over-current trip. Use cells rated for at least 5 A continuous.
