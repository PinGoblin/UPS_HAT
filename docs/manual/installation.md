# Installation

You need Raspberry Pi OS Bookworm or later, an internet connection, and a USB-C PD adapter that offers 9 V or 15 V at 3 A (see [Power sources](power-sources.md)).

**Minimum connections:** The PinGoblin UPS HAT+ on the Pi's 40-pin header, a battery pack in J3, and the USB-C adapter in J1.

| Connection | Status |
| --- | --- |
| 40-pin header to the Raspberry Pi | **(Required)** |
| J3: Battery pack, XT30 (see [Battery requirements](battery.md)) | **(Required)** for battery backup |
| J1: USB-C PD adapter | **(Required)** for the first start and for charging |

## 1. Connect power

1. Switch the battery pack on, if it has a switch, and plug its XT30 lead into J3.
2. Connect the USB-C adapter to J1. The Pi starts.

Make the first start on the adapter: Some packs, including the PinGoblin UPS Pack, give no output until the board has had USB-C power once.

!!! info "The Pi's own USB-C port"
    The Pi needs no supply of its own. If one is connected, the PinGoblin UPS HAT+ blocks it from feeding back into the board.

## 2. Enable I²C

Run `sudo raspi-config`, choose **Interface Options → I2C** and select **Yes**.

## 3. Install the software

```bash
sudo apt update
sudo apt install -y git python3-pip
sudo pip install --break-system-packages git+https://github.com/PinGoblin/UPS_HAT
```

## 4. Install the service

The service shuts the Pi down cleanly at 5 % charge, then switches the board off. Change `3000` to the capacity printed on one cell (mAh):

=== "2 cells (2S1P), such as the PinGoblin UPS Pack DUAL"

    ```bash
    sudo ups-hat install --pack dual --cell-mah 3000
    ```

=== "4 cells (2S2P), such as the PinGoblin UPS Pack QUAD"

    ```bash
    sudo ups-hat install --pack quad --cell-mah 3000
    ```

For other packs, use `--pack quad` for 4 cells or more.

## 5. Raspberry Pi 5 only: Allow full USB current

1. Add `usb_max_current_enable=1` to the end of `/boot/firmware/config.txt`.
2. Run `sudo rpi-eeprom-config --edit` and add `PSU_MAX_CURRENT=5000`.

## 6. Restart and check

```bash
sudo reboot
```

| Command | Expected result |
| --- | --- |
| `ups-hat status` | A report with the battery voltage and charge, and `Faults : none` |
| `systemctl status ups-hat` | `active (running)` |

If either check fails, see [Troubleshooting](troubleshooting.md).

## Change, update or remove the software

| To | Run |
| --- | --- |
| Change the pack type or cell capacity | `sudo ups-hat install --pack quad --cell-mah 3500` |
| Update the software | `sudo pip install --break-system-packages --force-reinstall --no-deps git+https://github.com/PinGoblin/UPS_HAT`, then `sudo ups-hat install` |
| Remove the software | `sudo ups-hat uninstall`, then `sudo pip uninstall --break-system-packages ups-hat` |

## Example: Read the board from your own program

Save this as `ups_example.py` and run it with `python3 ups_example.py`:

```python
from ups_hat import UPS, UPSError

try:
    ups = UPS(cells_parallel=1, cell_capacity_mah=3000)   # cells_parallel=2 for a QUAD pack
    s = ups.poll()
except (UPSError, OSError) as e:
    raise SystemExit("UPS HAT+ not available: %s" % e)

print(s.vbat, s.ibat, s.soc, s.on_battery)
print(s.fault_codes())
print(ups.report(s))
```

It prints the battery voltage (V), the battery current (A), the charge (%) and whether the Pi is on battery, then any fault codes and a full report. The [UPS HAT+ API](../api/index.md) documents every reading, and its [Complete example](../api/guide/example.md) is a full program that logs readings and reacts to power cuts.
