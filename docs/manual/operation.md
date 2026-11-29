# Operation

The PinGoblin UPS HAT+ has no processor of its own. The Raspberry Pi reads the board over I²C and decides when to shut down, so install the `ups-hat` service for safe shutdowns (see [Installation](installation.md)).

| State | What happens | LEDs |
| --- | --- | --- |
| Mains power | The adapter powers the Pi and charges the battery. | PWR on; CHG on while charging |
| Battery power | The battery powers the Pi with no interruption. | PWR on; CHG off |
| Low battery | The `ups-hat` service shuts the Pi down at 5 % charge. | PWR on until the shutdown completes |
| Off (ship mode) | After a shutdown on battery, the board disconnects the battery. Battery drain: 11 µA (final figure after prototype testing). | All off |
| Hardware cut-off | If no software acts, the output switches off at 5.6 V pack voltage (2.8 V per cell). | PWR off |

## Turning on and off

| To | Do |
| --- | --- |
| Turn on | Plug in the USB-C adapter, or press SW1 briefly to start from battery. |
| Turn off | Shut down the Pi with `sudo poweroff`. On battery, the board then switches itself off. On mains, the board stays on and the Pi halts: Unplug the adapter, or restart the Pi with its power button. |
| Restart after a power cut | Reconnect the adapter. The board wakes and the Pi starts, even if the battery was flat. |

!!! danger "Unplugging the pack"
    **Do not unplug the PinGoblin UPS Pack from J3 while the Pi runs on battery.** The Pi loses power at once, which can corrupt its SD card or SSD. With the adapter connected, unplugging the pack is safe.

## Pack switch and temperature cut-off

The pack's own switch turns its output off completely: Use it for storage and transport.

If the cells reach 59 °C, the pack switches itself off. After the switch is turned back ON, or the cells have cooled below 56 °C, the pack stays off until the board next has USB-C power: Connect the adapter to bring it back. On battery alone, the Pi loses power without a clean shutdown when the pack switches off, so give the pack ventilation and keep it out of the sun.

## Temperature limits

| Condition | Min | Max | Notes |
| --- | --- | --- | --- |
| Running, on the adapter or on battery | 0 °C | 45 °C | Air around the board and the pack. The Raspberry Pi 5 itself is rated to 50 °C |
| Charging the cells | 0 °C | 45 °C | Nothing on the board or the pack stops charging outside this range |
| Cells, at any time | – | 59 °C | The pack switches itself off at 59 °C and back on below 56 °C |
| Storage, board only | −20 °C | 60 °C | In its anti-static bag |
| Storage, cells, under a month | −20 °C | 45 °C | For long-term storage, keep them at 10–25 °C |

**Hot cars:** On a hot day the cabin of a parked car reaches 60–75 °C, beyond every limit above. Do not leave the pack in a parked car in summer. A Pi powered from the car keeps running from the adapter, but has no battery backup until the pack cools.

!!! danger "Cold"
    **Do not charge the pack below 0 °C.** Charging a cold lithium-ion cell plates lithium inside it, which permanently reduces its capacity and can cause an internal short circuit. Let a cold pack warm to room temperature before connecting the adapter. Frosts below 0 °C occur in inland and alpine Australia.

## Shutdown hook

The shutdown hook (installed with the service) runs at the end of every power-off:

| Situation | Action |
| --- | --- |
| No adapter | Ship mode: The board switches off. |
| Adapter connected, low-battery shutdown | Power-cycles the Pi, so it starts again on mains. |
| Adapter connected, normal shutdown | Nothing: The Pi halts and the board stays on. |
| Reboot | Nothing. |
