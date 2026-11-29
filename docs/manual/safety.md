# Important safety information

Lithium-ion battery packs store a lot of energy. Misuse can cause fire, burns or explosion. Read and follow these instructions, and the safety information that came with your battery pack.

## Actions that cause damage

- **Do not connect a LiFePO4 (3.2 V per cell) pack: The board over-charges it.**
- **Do not connect a pack wired backwards: The board has no reverse-polarity protection, and the pack damages it.**
- **Do not connect a pack without its own protection circuit: The board has no cell protection.**
- **Do not short the XT30 contacts on the board or the pack.**
- **Do not charge below 0 °C or above 45 °C: Charging a cold lithium-ion cell permanently damages it.**
- **Do not unplug the pack from J3 while the Pi runs on battery: The Pi loses power at once, which can corrupt its SD card or SSD.**

## Battery pack

- Use only 2S lithium-ion packs that meet [Battery requirements](battery.md). Never use a pack that is swollen, dented, leaking or hot.
- The board cannot measure the battery temperature, so nothing on the board stops charging in the cold or the heat: Charge only between 0 °C and 45 °C. Keep the pack out of direct sunlight and away from heat sources, including the board.
- Do not leave a charging pack near flammable materials.

## Board

- Disconnect the pack and the USB-C power before fitting or removing the board, or touching anything on the Pi's header.
- The inductors and power ICs become hot at the full 5 A load. Do not touch them while the board runs, and leave space for airflow around it.
- Do not run the board in an enclosure without ventilation, near water, or in condensing humidity.
- Use a USB-C power adapter from a reputable manufacturer, certified to your country's safety standards.
- Handle the board by its edges and use anti-static precautions: Electrostatic discharge can damage the components.
- Do not modify the board.

## Intended use

The PinGoblin UPS HAT+ is a power accessory for a Raspberry Pi in indoor, non-critical applications. Do not use it in medical, life-support or safety-critical equipment.

## In an emergency

If the board or the pack smells of burning, smokes, or becomes unusually hot: Disconnect the USB-C power, then disconnect the pack if it is safe to do so, and move away from it.
