# PinGoblin UPS HAT+ User Manual

The PinGoblin UPS HAT+ keeps a Raspberry Pi running from a 2-cell (2S) lithium-ion battery when mains power fails, and shuts the Pi down cleanly before the battery runs flat. It powers the Pi through the 40-pin header at 5.1 V and up to 5 A, so a Raspberry Pi 5 can run at full load with USB peripherals attached.

This manual covers the UPS HAT+ hardware revision D and its battery, the UPS Pack board Rev B (DUAL or QUAD). Read the [safety section](safety.md) before connecting a battery.

![UPS HAT+ Rev D (Ver 1.4), angled view of the top side](images/ups-hat-3d.png)

*UPS HAT+ Rev D (board marking Ver 1.4). The USB-C input is on the left edge, the 40-pin header's pins come through along the top edge, and the yellow XT30 battery connector J3 is at the bottom edge. Rendered from the production Gerber files.*

## Getting started

Set up a new board in this order:

1. [Important safety information](safety.md): Read this before fitting any cells.
2. [What's in the box](in-the-box.md): What is included, and what to buy separately.
3. [Battery requirements](battery.md): Which cells to fit in the UPS Pack.
4. [Installation](installation.md): Fit the board to the Pi and connect the pack.
5. [Raspberry Pi setup](pi-configuration.md): Install the software that shuts the Pi down safely.
6. [Test your setup](test-setup.md): A 10-minute power-cut test.

## Using the board

- [Operation](operation.md): Turning on and off, the LEDs, and temperature limits.
- [Software](software.md): What the service does, and its commands.
- [Power sources](power-sources.md): Which USB-C adapters work, and the power each gives.
- [Troubleshooting](troubleshooting.md)
- [Shipping, storage and disposal](shipping-storage.md)

## Reference

- [Key features](key-features.md)
- [Specifications](specifications.md)
- [Compatibility](compatibility.md)
- [Board overview](board-overview.md)
- [Appendix A: Electrical characteristics](appendix-a.md)
- [Appendix B: UPS HAT+ technical information](appendix-b.md)
- [Appendix C: UPS Pack technical information](appendix-c.md)
