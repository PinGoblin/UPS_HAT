# Glossary

| Term | Meaning |
| --- | --- |
| BQ25798 | The board's battery charger and monitor (I²C address 0x6B) |
| Callback | A function you register with [`on_fault`][ups_hat.board.UPS.on_fault] or [`on_clear`][ups_hat.board.UPS.on_clear]; `poll()` calls it when a fault appears or clears |
| `cells_parallel` | 1 for a 2-cell pack (`--pack dual`), 2 for a 4-cell pack (`--pack quad`) |
| Fault | A problem the library has found, with a code, a severity, a source and advice. See [Fault codes](faults.md) |
| Inferred | A fault worked out from measurements over time, rather than read from a chip |
| `--mock` | An option of the example scripts that runs them on a simulated board, with no hardware |
| NVM | The USB-C controller's non-volatile memory, programmed in the factory. It has limited write endurance |
| PD contract | The voltage and current agreed with the USB-C adapter, for example 9 V at 3 A |
| PDO | Power data object: One voltage and current the board offers to accept from the adapter |
| `poll()` | Reads everything from the board, updates the battery model and checks every fault rule; returns a [`Snapshot`][ups_hat.board.Snapshot] |
| Service (`ups-hat service`) | The monitoring loop installed by `sudo ups-hat install` |
| Severity | `info` (no action needed), `warning` (needs attention) or `critical` (act now) |
| Ship mode | The board's off state, entered with [`ship_mode()`][ups_hat.board.UPS.ship_mode]; it disconnects the battery |
| Shutdown hook | The script that systemd runs at the end of a shutdown; it calls [`power_off()`][ups_hat.board.UPS.power_off] |
| Snapshot | One complete set of readings and faults, returned by `poll()` |
| SoC | State of charge: How full the battery is, in % |
| State file | A JSON file that keeps the learned battery capacity and resistance between runs |
| STUSB4500 | The board's USB-C PD controller (I²C address 0x28) |
| TS | The charger's temperature-sense input; the board holds it at normal temperature |
