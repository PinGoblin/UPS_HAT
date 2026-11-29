# Important safety information

Lithium-ion cells store a lot of energy. Misuse can cause fire, burns or explosion. Read and follow these instructions.

## Actions that cause damage

- **Do not use LiFePO4 (3.2 V) cells: The board over-charges them.**
- **Do not connect a pack wired backwards: The board has no reverse-polarity protection, and the pack damages it.**
- **Do not mix cells of different makes, capacities, ages or voltages: On the QUAD pack they pass a large current between them the moment they are fitted.**
- **Do not short the cell terminals, the pack's test pads or the XT30 contacts.**
- **Do not charge below 0 °C or above 45 °C: Charging a cold cell permanently damages it.**
- **Do not unplug the pack from J3 while the Pi runs on battery: The Pi loses power at once, which can corrupt its SD card or SSD.**
- **Do not replace the pack's fuse: It is soldered to the pack board and is not user-serviceable. Contact PinGoblin support.**

## Cells

- Use only new, unprotected 18650 lithium-ion cells from a reputable manufacturer, rated for at least 5 A continuous discharge. Higher-rated cells run cooler and last longer.
- Never use cells that are swollen, dented, leaking or hot, or that have a torn or damaged wrap.
- Charge all the cells to within 0.1 V of each other before fitting them.
- Fit cells only with the pack's switch OFF, following the + marks in each holder. Half the holders face the other way.
- Third-party packs: Use only 2S lithium-ion packs that have their own protection circuit, with an XT30 plug wired + to pad 2.
- The board cannot measure the cell temperature. The pack switches itself off at 59 °C, but nothing stops charging in the cold: Charge only between 0 °C and 45 °C. Keep the cells out of direct sunlight and away from heat sources, including the board.
- Do not leave a charging pack near flammable materials.

## Board

- Disconnect the pack and the USB-C power before fitting or removing the board, or touching anything on the Pi's header.
- The inductors and power ICs become hot at the full 5 A load. Do not touch them while the board runs, and leave space for airflow around it.
- Do not run the board in an enclosure without ventilation, near water, or in condensing humidity.
- Use a USB-C power adapter from a reputable manufacturer, certified to your country's safety standards.
- Handle the board by its edges and use anti-static precautions: Electrostatic discharge can damage the components.
- Do not modify the boards.

## Intended use

The PinGoblin UPS HAT+ is a power accessory for a Raspberry Pi in indoor, non-critical applications. Do not use it in medical, life-support or safety-critical equipment.

## In an emergency

If the board or the pack smells of burning, smokes, or becomes unusually hot: Disconnect the USB-C power, then disconnect the pack if it is safe to do so, and move away from it.
