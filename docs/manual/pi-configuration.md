# Raspberry Pi setup

Install the software on the Raspberry Pi after fitting the PinGoblin UPS HAT+ ([Installation](installation.md)). The software shuts the Pi down cleanly before the battery runs flat, then switches the board off. Without it, the board still powers the Pi, but the Pi loses power without a clean shutdown when the battery runs out.

You need Raspberry Pi OS Bookworm or later and an internet connection. Run each command in a terminal on the Pi.

## 1. Enable I²C

Run `sudo raspi-config`, choose **Interface Options → I2C** and select **Yes**.

## 2. Install the software

```bash
sudo apt update
sudo apt install -y git python3-pip
sudo pip install --break-system-packages git+https://github.com/PinGoblin/UPS_HAT
```

This installs the `ups_hat` library and the `ups-hat` command.

## 3. Install the service

Choose the line for your pack, and change `3000` to the capacity printed on one of your cells (mAh):

=== "DUAL pack (2 cells)"

    ```bash
    sudo ups-hat install --pack dual --cell-mah 3000
    ```

=== "QUAD pack (4 cells)"

    ```bash
    sudo ups-hat install --pack quad --cell-mah 3000
    ```

The command installs and starts two things:

- **The `ups-hat` service:** Watches the battery every 2 s, and shuts the Pi down at 5 % charge.
- **The shutdown hook:** Switches the board off at the end of a shutdown on battery, so the pack does not drain while the Pi is halted.

It also sets the charge current for your pack: 1.5 A for a DUAL pack, 2.0 A for a QUAD pack. Use `--pack quad` for a third-party pack of 4 cells or more.

## 4. Raspberry Pi 5 only: Allow full USB current

A Raspberry Pi 5 cannot detect that the PinGoblin UPS HAT+ supplies 5 A, so it limits its USB ports to 600 mA and can show a low-power warning.

1. Add this line to the end of `/boot/firmware/config.txt` (`sudo nano /boot/firmware/config.txt`):

    ```
    usb_max_current_enable=1
    ```

2. Run `sudo rpi-eeprom-config --edit` and add this line:

    ```
    PSU_MAX_CURRENT=5000
    ```

## 5. Restart the Pi

```bash
sudo reboot
```

## 6. Check that it works

| Command | Expected result |
| --- | --- |
| `ups-hat status` | A report with the battery voltage and charge, and `Faults : none` |
| `systemctl status ups-hat` | `active (running)` |

If either check fails, see [Troubleshooting](troubleshooting.md).

Then run the power-cut test in [Test your setup](test-setup.md).

## Change the pack type or cell capacity

Run the install command again with the new values, for example:

```bash
sudo ups-hat install --pack quad --cell-mah 3500
```

The settings are kept in `/etc/default/ups-hat`. You can also edit that file and then run `sudo systemctl restart ups-hat`.

## Update the software

```bash
sudo pip install --break-system-packages --force-reinstall --no-deps git+https://github.com/PinGoblin/UPS_HAT
sudo ups-hat install
```

The second command keeps your settings and restarts the service with the new version.

## Remove the software

```bash
sudo ups-hat uninstall
sudo pip uninstall --break-system-packages ups-hat
```
