# Installation

You need:

- Four M2.5 standoffs with screws, tall enough to clear any cooler or heatsink on the Pi.
- A USB-C PD adapter that offers 9 V or 15 V at 3 A (see [Power sources](power-sources.md)).
- The UPS Pack board and its cells (see [Battery requirements](battery.md)).

## Fit the board

1. Shut down the Raspberry Pi and unplug all power, including its own USB-C supply.
2. If you use the Active Cooler or a heatsink, fit it to the Pi first.
3. Screw the four M2.5 standoffs to the Pi's mounting holes.
4. Line up the board's 40-pin header with the Pi's GPIO pins and press it down evenly until it sits on the standoffs. Check that no pins are offset by one row or column.
5. Fix the board to the standoffs with the four screws.

## Prepare and connect the pack

1. With the pack's switch OFF, measure each cell. All the cells must be within 0.1 V of each other.
2. Fit the cells following the + marks: BT1 (and BT3) first, then BT2 (and BT4). Half the holders face the other way.
3. Switch the pack ON and plug its XT30 lead into J3.

## First start

Connect the USB-C adapter to J1. The PWR LED lights, the Pi starts, and the CHG LED lights while the cells charge.

The first start must be on the adapter: A newly fitted pack gives no output until the board has had USB-C power once.

Then install the software: [Raspberry Pi setup](pi-configuration.md).

!!! warning "The Pi's own USB-C port"
    Do not connect a power supply to the Pi's own USB-C port. The PinGoblin UPS HAT+ supplies everything the Pi needs. If a supply is connected by mistake, the board's back-feed blocker stops it driving current into the board.

To start the board from battery alone, with no adapter, press SW1 briefly.
