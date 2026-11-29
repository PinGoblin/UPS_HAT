"""ups_hat.cli: the ups-hat command, run against the simulators."""

import io
import json
import os
import unittest
from contextlib import redirect_stdout
from unittest import mock

import helpers
from helpers import BoardTestCase, battery
from ups_hat import cli
from ups_hat.faults import CATALOGUE


class CliTests(BoardTestCase):
    def setUp(self):
        super().setUp()
        self.bus, self.ups = self.make()
        patcher = mock.patch.object(cli, "_ups", return_value=self.ups)
        self.factory = patcher.start()
        self.addCleanup(patcher.stop)

    def run_cli(self, *argv):
        out = io.StringIO()
        with redirect_stdout(out):
            code = cli.main(list(argv))
        return code, out.getvalue()

    def test_faults_lists_every_code_without_hardware(self):
        code, out = self.run_cli("faults")
        self.assertEqual(code, 0)
        self.factory.assert_not_called()
        lines = out.strip().splitlines()
        self.assertEqual(len(lines), len(CATALOGUE))
        self.assertEqual([ln.split()[0] for ln in lines], sorted(CATALOGUE))

    def test_status_is_default(self):
        for argv in ((), ("status",)):
            with self.subTest(argv=argv):
                code, out = self.run_cli(*argv)
                self.assertEqual(code, 0)
                self.assertIn("Power source : adapter", out)

    def test_json(self):
        code, out = self.run_cli("json")
        self.assertEqual(code, 0)
        d = json.loads(out)
        self.assertAlmostEqual(d["vbat"], 7.8)
        self.assertTrue(d["charger_ok"])

    def test_registers(self):
        code, out = self.run_cli("registers")
        lines = out.strip().splitlines()
        self.assertEqual(len(lines), 0x49)
        self.assertEqual(lines[0x48], "0x48: 0x19")

    def test_pd(self):
        code, out = self.run_cli("pd")
        self.assertEqual(code, 0)
        self.assertIn('"ram_count": 3', out)
        self.assertIn("contract: Contract(source PDO 2, 3.00 A)", out)

    def test_poweroff(self):
        battery(self.bus)
        self.assertEqual(self.run_cli("poweroff"), (0, "ship\n"))
        helpers.mains(self.bus)
        self.assertEqual(self.run_cli("poweroff"), (0, "none\n"))
        self.assertEqual(self.run_cli("poweroff", "low"), (0, "reset\n"))

    def test_watch_until_interrupted(self):
        with mock.patch.object(cli.time, "sleep", side_effect=[None, KeyboardInterrupt]) as sleep:
            with self.assertRaises(KeyboardInterrupt):
                self.run_cli("watch", "0.5")
        sleep.assert_called_with(0.5)

    def test_unknown_command(self):
        code, out = self.run_cli("frobnicate")
        self.assertEqual(code, 2)
        self.assertIn("Command-line tool", out)


class FactoryTests(unittest.TestCase):
    """cli._ups reads its settings from the environment."""

    def test_defaults(self):
        with mock.patch.dict(os.environ, {}, clear=True), \
                mock.patch("os.makedirs") as mk, mock.patch("ups_hat.UPS") as UPS:
            cli._ups([])
        mk.assert_called_once_with("/var/lib/ups-hat", exist_ok=True)
        UPS.assert_called_once_with(cells_parallel=1, cell_capacity_mah=3000.0, state_file=cli.DEFAULT_STATE)

    def test_environment(self):
        env = {"UPS_HAT_CELLS_PARALLEL": "2", "UPS_HAT_CELL_MAH": "3500", "UPS_HAT_STATE": "/tmp/x/s.json"}
        with mock.patch.dict(os.environ, env, clear=True), \
                mock.patch("os.makedirs"), mock.patch("ups_hat.UPS") as UPS:
            cli._ups([])
        UPS.assert_called_once_with(cells_parallel=2, cell_capacity_mah=3500.0, state_file="/tmp/x/s.json")

    def test_unwritable_state_dir_disables_state(self):
        with mock.patch.dict(os.environ, {}, clear=True), \
                mock.patch("os.makedirs", side_effect=PermissionError), mock.patch("ups_hat.UPS") as UPS:
            cli._ups([])
        self.assertIsNone(UPS.call_args.kwargs["state_file"])

    def test_module_entry_point(self):
        import runpy
        import sys
        with mock.patch("sys.argv", ["ups-hat", "faults"]), redirect_stdout(io.StringIO()), \
                mock.patch.dict(sys.modules):
            sys.modules.pop("ups_hat.cli", None)     # run it fresh, as `python -m ups_hat.cli` would
            with self.assertRaises(SystemExit) as cm:
                runpy.run_module("ups_hat.cli", run_name="__main__")
        self.assertEqual(cm.exception.code, 0)


class ServiceInstallTests(unittest.TestCase):
    """ups-hat install / uninstall write and remove the service files under a test root."""

    def setUp(self):
        import tempfile
        self.root = tempfile.mkdtemp()
        self.calls = []
        self.addCleanup(__import__("shutil").rmtree, self.root)

    def systemctl(self, *args):
        self.calls.append(args)
        return 0

    def install(self, *argv):
        with redirect_stdout(io.StringIO()):
            return cli._install(list(argv), root=self.root, systemctl=self.systemctl)

    def read(self, rel):
        with open(os.path.join(self.root, rel)) as f:
            return f.read()

    def test_install_writes_settings_unit_and_hook(self):
        self.assertEqual(self.install("--pack", "quad", "--cell-mah", "3500"), 0)
        self.assertIn("UPS_HAT_CELLS_PARALLEL=2", self.read(cli.SETTINGS))
        self.assertIn("UPS_HAT_CELL_MAH=3500", self.read(cli.SETTINGS))
        unit = self.read(cli.UNIT)
        self.assertIn("EnvironmentFile=-/etc/default/ups-hat", unit)
        self.assertIn("-m ups_hat.cli service", unit)
        self.assertNotIn("After=multi-user.target", unit)     # would be an ordering cycle with WantedBy
        hook = self.read(cli.HOOK)
        self.assertTrue(os.stat(os.path.join(self.root, cli.HOOK)).st_mode & 0o111)
        self.assertIn(". /etc/default/ups-hat", hook)
        self.assertIn("-m ups_hat.cli poweroff low", hook)
        self.assertEqual(self.calls, [("daemon-reload",), ("enable", "ups-hat"), ("restart", "ups-hat")])

    def test_reinstall_keeps_settings_unless_given(self):
        self.install("--pack", "quad", "--cell-mah", "3500")
        self.install()
        self.assertIn("UPS_HAT_CELLS_PARALLEL=2", self.read(cli.SETTINGS))
        self.assertIn("UPS_HAT_CELL_MAH=3500", self.read(cli.SETTINGS))
        self.install("--pack", "dual")
        self.assertIn("UPS_HAT_CELLS_PARALLEL=1", self.read(cli.SETTINGS))

    def test_install_rejects_bad_options(self):
        self.assertEqual(self.install("--pack", "triple"), 2)
        self.assertEqual(self.install("--cell-mah", "lots"), 2)
        self.assertEqual(self.calls, [])

    def test_install_needs_root(self):
        out = io.StringIO()
        with mock.patch("os.geteuid", return_value=1000), redirect_stdout(out):
            self.assertEqual(cli._install([], root="/", systemctl=self.systemctl), 1)
            self.assertEqual(cli._uninstall(root="/", systemctl=self.systemctl), 1)
        self.assertIn("sudo", out.getvalue())
        self.assertEqual(self.calls, [])

    def test_uninstall_removes_everything(self):
        self.install()
        self.calls.clear()
        with redirect_stdout(io.StringIO()):
            self.assertEqual(cli._uninstall(root=self.root, systemctl=self.systemctl), 0)
        for rel in (cli.SETTINGS, cli.UNIT, cli.HOOK):
            self.assertFalse(os.path.exists(os.path.join(self.root, rel)))
        self.assertEqual(self.calls, [("disable", "--now", "ups-hat"), ("daemon-reload",)])

    def test_systemctl_runs_systemctl(self):
        with mock.patch("subprocess.call", return_value=0) as call:
            self.assertEqual(cli._systemctl("restart", "ups-hat"), 0)
        call.assert_called_once_with(["systemctl", "restart", "ups-hat"])

    def test_install_on_the_real_root_notes_missing_i2c(self):
        out = io.StringIO()
        real_exists = os.path.exists
        with mock.patch("os.geteuid", return_value=0), mock.patch("os.makedirs"), \
                mock.patch("os.chmod"), mock.patch("builtins.open", mock.mock_open()), \
                mock.patch("os.path.exists", side_effect=lambda p: False if p == "/dev/i2c-1" else real_exists(p)), \
                redirect_stdout(out):
            self.assertEqual(cli._install([], root="/", systemctl=self.systemctl), 0)
        self.assertIn("raspi-config", out.getvalue())

    def test_main_dispatches_install_and_uninstall(self):
        with mock.patch.object(cli, "_install", return_value=0) as ins, \
                mock.patch.object(cli, "_uninstall", return_value=0) as un:
            self.assertEqual(cli.main(["install", "--pack", "dual"]), 0)
            self.assertEqual(cli.main(["uninstall"]), 0)
        ins.assert_called_once_with(["--pack", "dual"])
        un.assert_called_once_with()


class ServiceLoopTests(BoardTestCase):
    """ups-hat service: status.json every poll, and a clean shutdown at low battery."""

    def setUp(self):
        import tempfile
        super().setUp()
        self.dir = tempfile.mkdtemp()
        self.addCleanup(__import__("shutil").rmtree, self.dir)

    def test_writes_status_and_does_not_shut_down_on_mains(self):
        _, u = self.make()
        off = mock.Mock()
        with redirect_stdout(io.StringIO()):
            cli._service(u, run_dir=self.dir, flag=os.path.join(self.dir, "lowbatt"), polls=2, period=0, poweroff=off)
        with open(os.path.join(self.dir, "status.json")) as f:
            self.assertTrue(json.load(f)["charger_ok"])
        off.assert_not_called()

    def test_low_battery_flags_and_powers_off_once(self):
        _, u = self.make()
        off = mock.Mock()
        flag = os.path.join(self.dir, "lowbatt")
        snap = u.poll()
        snap.should_shutdown, snap.vbat, snap.soc = True, 6.2, 4.0
        with mock.patch.object(u, "poll", return_value=snap), redirect_stdout(io.StringIO()):
            cli._service(u, run_dir=self.dir, flag=flag, polls=3, period=0, poweroff=off)
        self.assertTrue(os.path.exists(flag))
        off.assert_called_once_with()

    def test_logs_mains_lost_and_back(self):
        bus, u = self.make()
        out = io.StringIO()
        real_poll = u.poll
        steps = iter([helpers.mains, battery, helpers.mains])

        def poll():
            next(steps)(bus)
            return real_poll()
        with mock.patch.object(u, "poll", side_effect=poll), redirect_stdout(out):
            cli._service(u, run_dir=self.dir, flag=os.path.join(self.dir, "lowbatt"), polls=3, period=0,
                         poweroff=mock.Mock())
        self.assertIn("Mains lost: running on the battery", out.getvalue())
        self.assertIn("Mains back: running on the adapter", out.getvalue())

    def test_service_ups_reads_settings(self):
        env = {"UPS_HAT_CELLS_PARALLEL": "2", "UPS_HAT_CELL_MAH": "3500", "UPS_HAT_LOW_SOC": "8",
               "UPS_HAT_STATE": "/tmp/x/s.json"}
        with mock.patch.dict(os.environ, env, clear=True), mock.patch("os.makedirs"), \
                mock.patch("ups_hat.UPS") as UPS:
            cli._service_ups()
        UPS.assert_called_once_with(cells_parallel=2, cell_capacity_mah=3500.0, low_battery_soc=8.0,
                                    state_file="/tmp/x/s.json")

    def test_main_runs_service(self):
        with mock.patch.object(cli, "_service_ups", return_value="u"), \
                mock.patch.object(cli, "_service", return_value=0) as svc:
            self.assertEqual(cli.main(["service"]), 0)
        svc.assert_called_once_with("u")


if __name__ == "__main__":
    unittest.main()
