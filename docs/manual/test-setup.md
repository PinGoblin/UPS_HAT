# Test your setup

Run these four tests once after [Raspberry Pi setup](pi-configuration.md). They take 10 minutes and prove that the PinGoblin UPS HAT+ protects the Pi from a power cut. Run each command in a terminal on the Pi.

## 1. On mains

With the USB-C adapter connected, run:

```bash
ups-hat status
```

| Line | Expected |
| --- | --- |
| `Power source` | `adapter` |
| `USB-C PD` | `9 V contract, 3.00 A` or `15 V contract, 3.00 A` |
| `Battery` | The pack voltage, 6.0–8.2 V, and the charge state, for example `fast charge (CC)` or `charge done` |
| `Faults` | `none` |

If `USB-C PD` is missing or shows `5 V`, the adapter does not offer 9 V or 15 V at 3 A: See [Power sources](power-sources.md).

## 2. Power cut

1. Run `ups-hat watch`.
2. Unplug the USB-C adapter.

    | Check | Expected |
    | --- | --- |
    | The Pi | Keeps running, with no restart |
    | `Power source` | Changes to `battery` |
    | `Battery` current | Negative: The pack is supplying the Pi |
    | `Time to empty` | Appears after a minute |
    | PWR LED | Stays on |

3. Plug the adapter back in. `Power source` returns to `adapter` and the pack starts charging again.
4. Press Ctrl+C to stop `ups-hat watch`.

## 3. The service saw it

```bash
journalctl -u ups-hat -n 20
```

The log shows `Mains lost: running on the battery`, then `Mains back: running on the adapter`, at the times you unplugged and replugged the adapter.

## 4. Shutdown on battery

1. Unplug the USB-C adapter.
2. Run `sudo poweroff`.
3. After the Pi has shut down, the PWR LED goes off: The board is in ship mode and the pack is disconnected.
4. Press SW1 briefly. The PWR LED lights and the Pi starts.
5. Plug the adapter back in.

If the PWR LED stays on after step 3, the shutdown hook is not installed: Run `sudo ups-hat install` again (see [Raspberry Pi setup](pi-configuration.md)).

## Optional: A full discharge

This test takes several hours. It confirms the low-battery shutdown and measures your runtime.

1. Charge the pack until `ups-hat status` shows `charge done`.
2. Unplug the adapter and note the time. Leave the Pi running its normal work.
3. At 5 % charge, the Pi shuts itself down and the board switches off. Note the time: That is your runtime.
4. Plug the adapter back in. The board wakes and the Pi starts by itself.

Compare your runtime with the table in [Battery requirements](battery.md). A much shorter runtime means worn or mismatched cells.
