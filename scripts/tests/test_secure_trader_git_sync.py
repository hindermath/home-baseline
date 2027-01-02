# Geräteauswahl ohne Projektzugriff prüfen / Verify device routing without project access.
import importlib.util
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "secure-trader-git-sync.py"
spec = importlib.util.spec_from_file_location("device_sync", SCRIPT)
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)
context = sync.context


class DeviceRouting(unittest.TestCase):
    def setUp(self):
        self.base = json.loads((sync.ROOT / sync.PRIMARY).read_bytes())
        self.base["expiresOn"] = "2099-12-31"
        self.base["approvalBindingSha256"] = context.approval_binding_sha256(self.base)
        self.digest = "a" * 64
        self.extra = sync.for_device(self.base, self.digest)

    def test_host_selector_is_bound_separately_from_the_container(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp).resolve()
            root = home / "home-baseline-source"
            script = root / "scripts/secure-trader-git-sync.py"
            script.parent.mkdir(parents=True)
            script.write_bytes(b"fixture")
            approval = home / self.base["approvalPath"]
            approval.parent.mkdir(parents=True)
            approval.write_bytes(b"Host-CLI SHA-256: " + hashlib.sha256(script.read_bytes()).hexdigest().encode())
            data = dict(self.base, approvalSha256=hashlib.sha256(approval.read_bytes()).hexdigest())
            with patch.object(sync, "ROOT", root):
                sync.verify_host(data, home)
                script.write_bytes(b"changed")
                with self.assertRaisesRegex(ValueError, "selector"):
                    sync.verify_host(data, home)
                approval.write_bytes(b"changed")
                with self.assertRaisesRegex(ValueError, "decision"):
                    sync.verify_host(data, home)

    def test_select_independent_enrollments(self):
        self.assertEqual(sync.select_contract(self.base, self.base["deviceBinding"]), sync.PRIMARY)
        fields = {k for k in self.extra if self.extra[k] != self.base[k]}
        self.assertEqual(fields, {"deviceBinding", "approvalBindingSha256"})
        with patch.object(sync, "committed", return_value=self.extra):
            self.assertEqual(sync.select_contract(self.base, self.digest),
                             f"{sync.DEVICE_DIR}/{self.digest}.json")

    def test_unknown_or_changed_contract_stops_before_transport(self):
        with patch.object(sync, "committed", side_effect=ValueError("Unknown device")):
            with self.assertRaisesRegex(ValueError, "Unknown"):
                sync.select_contract(self.base, self.digest)
        for key, value in (("expiresOn", "2098-01-01"), ("container", "other"),
                           ("approvedImage", "sha256:" + "f"*64), ("deviceBinding", "b"*64)):
            changed = dict(self.extra, **{key: value})
            changed["approvalBindingSha256"] = context.approval_binding_sha256(changed)
            with self.subTest(key=key), patch.object(sync, "committed", return_value=changed):
                with self.assertRaisesRegex(ValueError, "differs"):
                    sync.select_contract(self.base, self.digest)
        with self.assertRaises(ValueError):
            sync.for_device(self.base, "../invalid")

    def test_uncommitted_record_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / "contract.json").write_text(json.dumps(self.extra), encoding="utf-8")
            with patch.object(sync, "ROOT", root), patch.object(sync.subprocess, "check_output",
                                                                return_value=b"{}"):
                with self.assertRaisesRegex(ValueError, "committed"):
                    sync.committed("contract.json")


if __name__ == "__main__":
    unittest.main()
