# Operation

## The switch

| Use | Switch | Drain |
| --- | --- | --- |
| Normal use | ON | 0.56 mA (temperature monitor running) |
| Unused for more than a few days | OFF | 0.3 mA |
| Unused for more than a month | OFF, cells removed | – |

Switching ON restores the output at once, whether or not the pack is plugged into the PinGoblin UPS HAT+.

## Automatic cut-offs

The pack switches itself off in these cases. None of them harms the pack.

| Event | Trips at | What happens | Reset |
| --- | --- | --- | --- |
| Cell full | Any cell at 4.25 V | Charging stops; discharge still works | Automatic, once the cell falls back |
| Cell empty | Any cell at 2.80 V (pack 5.6 V) | Output off | Connect a charger: The pack switches on once it accepts charge |
| Over-current | 9–17 A | Output off | Automatic, once the load is removed or charging starts |
| Short circuit | 1 V across the protection MOSFETs | Output off within 0.4 ms | Remove the short: The pack recovers by itself |
| Charge over-current | 10 A into the pack | Charging stops | Automatic, once the charger is removed |
| Too hot | 60 °C at a sensor | Whole pack off | Automatic, below 56 °C |
| Cell missing or at 0 V | – | Output stays off | Fit a good cell |

On the PinGoblin UPS HAT+, the software shuts the Raspberry Pi down at 5 % charge or 6.2 V under load, well before the pack's own 5.6 V cut-off.

## Balancing

While charging, a cell that reaches 4.20 V is bled at 35 mA until it falls below 4.19 V. At the PinGoblin UPS HAT+ default charge of 8.2 V (4.10 V per cell), balancing acts only when the cells have drifted 0.1 V or more apart. Balancing is slow by design: It cannot correct a badly mismatched or failing cell.

## Temperature

The 60 °C cut-off is a safety limit, not a normal operating point. If it trips, improve the ventilation, reduce the load or charge current, or move the pack away from heat sources, including the Raspberry Pi.
