from __future__ import annotations

import json
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path


TOOLS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(TOOLS))

from robotlib import core
import yaml


class CoreContractTest(unittest.TestCase):
    def test_redacts_secret_and_home(self) -> None:
        value = core.redact(f"password=bad {Path.home()}/private")
        self.assertNotIn("bad", value)
        self.assertNotIn(str(Path.home()), value)

    def test_local_config_rejects_unknown_keys(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "local.yaml"
            path.write_text("schema_version: 1\nunknown: true\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                core.load_local_config(path)

    def test_local_config_rejects_placeholder_device(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "local.yaml"
            path.write_text(
                "schema_version: 1\ndevice_aliases:\n  pico:\n    kind: pico\n    usb_serial: replace-me\n",
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                core.load_local_config(path)

    def test_result_contract_validates(self) -> None:
        payload = core.result("test")
        payload["checks"].append(core.check("contract", "pass", "valid", "valid"))
        core.finish(payload)
        core.validate_result(payload)

    def test_exit_code_families(self) -> None:
        payload = core.result("test")
        payload["outcome"] = "blocked"
        payload["checks"] = [core.check("device", "blocked", "present", "absent", category="device_absent")]
        self.assertEqual(core.exit_code(payload), 21)

    def test_gate_three_records_each_confirmation(self) -> None:
        with mock.patch.object(sys.stdin, "isatty", return_value=True), mock.patch(
            "builtins.input", side_effect=["y", "y", "y", "y", "y"]
        ):
            approvals = core.request_approval(3, "pico", "STOP-001", "pico_control", "safe stop")
        self.assertEqual(len(approvals), 5)

    def test_platform_descriptions_use_protocol_one(self) -> None:
        for name in ("android", "esp32", "pico"):
            payload = core.describe(name)
            self.assertEqual(payload["environment"]["adapter_protocol"], 1)
            self.assertTrue(payload["environment"]["scenarios"])

    def test_integration_scenarios_have_adapter_actions(self) -> None:
        registry = yaml.safe_load((core.ROOT / "docs" / "reference" / "scenario-registry.yaml").read_text(encoding="utf-8"))
        descriptions = {name: core.describe(name)["environment"]["scenarios"] for name in ("android", "esp32", "pico")}
        for scenario in registry["scenarios"]:
            platform = "pico" if scenario["target"].startswith("pico-") else scenario["target"]
            actions = {entry["id"]: entry for entry in descriptions[platform]}
            self.assertIn(scenario["adapter_action"], actions)
            self.assertEqual(actions[scenario["adapter_action"]]["gate"], scenario["gate"])


if __name__ == "__main__":
    unittest.main()

class WorkflowToolTest(unittest.TestCase):
    def test_existing_authority_is_scoped_and_not_human_confirmation(self):
        with mock.patch.object(sys.stdin, 'isatty', return_value=False):
            record = core.request_approval(1, 'esp32', 'esp32-device', 'gateway', 'flash', 'implement approved transport work')
            self.assertIn('agent-reported existing user authorization', record[0])
            for gate in [0, 2, 3, 4]:
                with self.assertRaises(PermissionError):
                    core.request_approval(gate, 'pico', 'test', 'control', 'operation', 'approved')
            for alias, text in [(None, 'approved'), ('control', '')]:
                with self.assertRaises(PermissionError):
                    core.request_approval(1, 'pico', 'test', alias, 'operation', text)
            with self.assertRaises(PermissionError):
                core.request_approval(1, 'pico', 'test', 'control', 'operation')

    def test_unknown_scenario_never_defaults_to_host_gate(self):
        with mock.patch.object(core, 'describe', return_value={'environment': {'scenarios': []}}):
            with self.assertRaises(ValueError):
                core.resolve_gate('esp32', 'unknown')

    def test_device_alias_requires_stable_identity_and_platform(self):
        config = {'device_aliases': {'control': {'kind': 'pico', 'usb_serial': 'unique'}}}
        device = {'kind': 'serial', 'stable_id': 'unique', 'source': 'serial-by-id', 'port': '/dev/ttyACM0'}
        with mock.patch.object(core, 'load_local_config', return_value=config), mock.patch.object(core, 'passive_devices', return_value=[device]):
            self.assertEqual(core.resolve_device('control', 'pico')['observed'], device)
            with self.assertRaises(ValueError): core.resolve_device('control', 'esp32')
        for devices in [[], [device, device], [{**device, 'source': 'transient-device-node'}]]:
            with mock.patch.object(core, 'load_local_config', return_value=config), mock.patch.object(core, 'passive_devices', return_value=devices):
                with self.assertRaises(ValueError): core.resolve_device('control')

    def test_capture_is_bounded_exclusive_and_closes_after_failure(self):
        serial = mock.Mock()
        connection = serial.Serial.return_value
        connection.read.side_effect = OSError('disconnected')
        with tempfile.TemporaryDirectory() as directory, mock.patch.dict(sys.modules, {'serial': serial}), mock.patch.object(core, 'port_holders', return_value=[]):
            path = Path(directory) / 'capture.log'
            with self.assertRaises(OSError): core.capture_serial('/dev/ttyACM0', 1, path, dtr=True, rts=False)
            connection.open.assert_called_once()
            connection.close.assert_called_once()
            self.assertTrue(connection.dtr)
            self.assertFalse(connection.rts)
            self.assertEqual(serial.Serial.call_args.kwargs['baudrate'], 115200)
            self.assertTrue(serial.Serial.call_args.kwargs['exclusive'])
            connection.reset_mock()
            with self.assertRaises(FileExistsError): core.capture_serial('/dev/ttyACM0', 1, path, dtr=True, rts=False)
            connection.open.assert_not_called()
            with mock.patch.object(core, 'port_holders', return_value=[123]):
                with self.assertRaises(ValueError): core.capture_serial('/dev/ttyACM0', 1, path, dtr=True, rts=False)
            for duration in [float('nan'),float('inf'),0,-1,301]:
                with self.assertRaises(ValueError): core.capture_serial('/dev/ttyACM0', duration, path, dtr=True, rts=False)

    def test_visibility_reports_restricted_view(self):
        with mock.patch.object(Path, 'iterdir', return_value=iter([Path('/sys/class/tty/ttyUSB0')])):
            self.assertEqual(core.device_visibility([])['status'], 'limited')
        with mock.patch.object(Path, 'iterdir', side_effect=PermissionError):
            self.assertEqual(core.device_visibility([])['status'], 'unknown')

class ExactAliasTests(unittest.TestCase):
    def test_partial_usb_serial_is_not_identity(self):
        device={'kind':'serial','stable_id':'usb-Raspberry_Pi_Pico_abcdef-if00','source':'serial-by-id','port':'/dev/ttyACM0'}
        for identity in ['abcdef',device['stable_id'],'abc']:
            config={'device_aliases':{'control':{'kind':'pico','usb_serial':identity}}}
            with mock.patch.object(core,'load_local_config',return_value=config), mock.patch.object(core,'passive_devices',return_value=[device]):
                if identity=='abc':
                    with self.assertRaises(ValueError):core.resolve_device('control')
                else:self.assertEqual('/dev/ttyACM0',core.resolve_device('control')['observed']['port'])

class PlatformConsoleProfileTests(unittest.TestCase):
    def test_platform_profiles_and_silence_result(self):
        import importlib.util
        import json
        for platform, dtr in [('pico',True),('esp32',False)]:
            spec=importlib.util.spec_from_file_location('console_'+platform,core.ROOT/('robot-'+platform+'-platform/tools/robot_adapter.py'))
            adapter=importlib.util.module_from_spec(spec);spec.loader.exec_module(adapter)
            with tempfile.TemporaryDirectory() as directory:
                device=Path(directory)/'device.json';device.write_text(json.dumps({'observed':{'port':'/dev/test-console'}}))
                for size in [0,4]:
                    with mock.patch.object(core,'capture_serial',return_value={'path':str(Path(directory)/'capture.log'),'bytes':size}) as capture:
                        result=adapter.monitor(str(device),1,str(Path(directory)/'capture.log'))
                        self.assertEqual('pass' if size else 'inconclusive',result['outcome'])
                        self.assertEqual({'dtr':dtr,'rts':False},capture.call_args.kwargs)
                        self.assertTrue(result['environment']['console_attachment_may_reset'])
