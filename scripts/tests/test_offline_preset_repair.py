"""Offline and rollback regressions, without network, Podman or a live project."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

LIB = Path(__file__).resolve().parents[1] / "lib"
sys.path.insert(0, str(LIB))
import maintenance_container_worker as worker
import maintenance_preset_repair as repair


class OfflineTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.repo = self.root / "repo"
        self.repo.mkdir()
        (self.repo / ".git").mkdir()
        self.cache = self.root / "archives"
        self.cache.mkdir()
        self.matrix = []
        self.lock = []
        for name in ("first", "second"):
            archive = self.cache / (name + ".zip")
            with zipfile.ZipFile(archive, "w") as package:
                package.comment = b"a"*40
                package.writestr("payload/preset.yml", f'preset:\n  id: "{name}"\n  version: "1.0.0"\n')
            url = "https://github.com/hindermath/spec-kit-preset-" + name
            item = dict(id=name, repository=url, archiveUrl=url+"/archive/refs/tags/v1.0.0.zip")
            self.matrix.append(dict(item, version="v1.0.0", priority=len(self.lock)+1))
            self.lock.append(dict(item, tag="v1.0.0", commit="a"*40,
                                  archiveSha256=hashlib.sha256(archive.read_bytes()).hexdigest()))

    def unpack(self):
        return repair.prepare(self.matrix, self.lock, self.cache, self.root / "packages")

    def test_missing_registered_surface_blocks(self):
        old = {"first": {"registered_commands": {"codex": ["one"], "claude": ["one"]}}}
        new = {"first": {"registered_commands": {"codex": ["one"]}}}
        with self.assertRaisesRegex(ValueError, "registration"):
            repair.verify_surfaces(old, new)
        repair.verify_surfaces(old, old)

    @unittest.skipIf(sys.platform == "win32", "POSIX executable bit")
    def test_metadata_stripping_copy_is_rejected(self):
        source = self.cache / "check.sh"
        source.write_text("exit 0")
        source.chmod(0o755)
        dest = self.repo / repair.PRESETS / "first" / source.name
        dest.parent.mkdir(parents=True)
        dest.write_bytes(source.read_bytes())
        dest.chmod(0o644)
        with self.assertRaisesRegex(ValueError, "executable"):
            repair.verify_modes(self.repo, {"first": self.cache})
        dest.chmod(0o755)
        repair.verify_modes(self.repo, {"first": self.cache})

        dest.unlink()
        with self.assertRaisesRegex(ValueError, "Missing executable"):
            repair.verify_modes(self.repo, {"first": self.cache})

    def test_candidate_skill_loss_before_finalize(self):
        old = {"first": {"registered_skills": ["a", "b"]}}
        registry = self.repo / repair.REGISTRY
        registry.parent.mkdir(parents=True)
        for skills in (["a"], ["b", "c", "a"]):
            registry.write_text(json.dumps({"presets": {"first": {"registered_skills": skills}}}))
            with patch.object(repair, "compose_skills"):
                if len(skills) == 1:
                    with self.assertRaisesRegex(ValueError, "Skill registration loss"):
                        repair.finalize(self.repo, {}, old)
                else:
                    self.assertIn(repair.REGISTRY, repair.finalize(self.repo, {}, old))

    @unittest.skipIf(sys.platform == "win32", "POSIX executable bit")
    def test_missing_executable_stops_candidate_before_publish(self):
        (self.repo / ".specify").mkdir()
        matrix = json.loads(repair.MATRIX.read_bytes())["presets"]
        packages = {item["id"]: self.cache for item in matrix}
        tool = self.cache / "check.sh"
        tool.write_text("exit 0")
        tool.chmod(0o755)
        with (patch.object(repair, "prepare", return_value=packages),
              patch.object(repair, "revision", return_value="a"*40),
              patch.object(repair, "require_clean"), patch.object(repair, "validate"),
              patch.object(repair.subprocess, "run"), patch.object(repair, "publish") as publish):
            with self.assertRaisesRegex(ValueError, "Missing executable"):
                repair.repair(self.repo, repair.MATRIX, self.cache, False)
            publish.assert_not_called()

    def test_hash_and_identity(self):
        self.assertEqual(list(self.unpack()), ["first", "second"])

    def test_wrong_commit_or_priority(self):
        self.lock[0]["commit"] = "b" * 40
        with self.assertRaisesRegex(ValueError, "commit mismatch"):
            self.unpack()
        self.lock[0]["commit"] = "a" * 40
        self.matrix[0]["priority"] = 0
        with self.assertRaisesRegex(ValueError, "priority"):
            self.unpack()

    def test_preserve_git_executable_bit(self):
        archive = self.cache / "second.zip"
        entry = zipfile.ZipInfo("payload/check.sh")
        entry.external_attr = 0o100755 << 16
        with zipfile.ZipFile(archive, "a") as package:
            package.writestr(entry, "exit 0")
        self.lock[-1]["archiveSha256"] = hashlib.sha256(archive.read_bytes()).hexdigest()
        script = self.unpack()["second"] / "check.sh"
        self.assertTrue(script.is_file())
        if sys.platform != "win32":
            self.assertTrue(script.stat().st_mode & 0o111)

    def test_lost_wrapper_blocks_publication(self):
        file = self.repo / ".agents/skills/speckit-plan/SKILL.md"
        file.parent.mkdir(parents=True)
        file.write_text("apply the Security Governance preset:")
        with self.assertRaisesRegex(ValueError, "Incomplete composition"):
            repair.compose_skills(self.repo, {"security-governance": {"version": "1"}})

    def test_interrupted_repair_blocks_rerun(self):
        marker = self.repo / ".specify/.preset-repair"
        marker.mkdir(parents=True)
        with self.assertRaisesRegex(ValueError, "Interrupted repair"):
            repair.repair(self.repo, repair.MATRIX, self.cache, True)
        self.assertTrue(marker.exists())

    def test_dirty_worktree(self):
        with patch.object(repair.subprocess, "run", return_value=subprocess.CompletedProcess([], 0, " M README.md")):
            with self.assertRaisesRegex(ValueError, "Dirty worktree"):
                repair.require_clean(self.repo)

    def test_bad_last_archive_stops_before_install(self):
        (self.cache / "second.zip").write_bytes(b"bad")
        with self.assertRaises(ValueError):
            self.unpack()

    def test_missing_archive(self):
        (self.cache / "second.zip").unlink()
        with self.assertRaises((ValueError, FileNotFoundError)):
            self.unpack()

    def test_traversal_rejected_even_with_matching_hash(self):
        archive = self.cache / "second.zip"
        with zipfile.ZipFile(archive, "a") as package:
            package.writestr("payload/../escape", "no")
        self.lock[-1]["archiveSha256"] = hashlib.sha256(archive.read_bytes()).hexdigest()
        with self.assertRaises(ValueError):
            self.unpack()
        self.assertFalse((self.root / "packages/escape").exists())

    @patch.object(worker.pathlib.Path, "is_file", return_value=True)
    @patch.object(worker.os, "access", side_effect=lambda path, mode: mode == worker.os.X_OK)
    def test_preview_has_same_repair_parameters(self, access, regular):
        config = self.root / "scripts/config"
        config.mkdir(parents=True)
        (config / "spec-kit-preset-profiles.json").write_text(json.dumps({
            "profiles": {"standard": {"presetConfig": "scripts/config/spec-kit-constitution-governance-presets.json"}}}))
        record = dict(containerPath=str(self.repo), containerRoot=str(self.root), targetId="test", registry={})
        payload = dict(source=str(self.root), phase="preset-profiles", defaultPresetProfile="standard",
                       entries=[record], mode="update", repairDrift=True)
        def run(args, **kwargs):
            output = ("a"*40 if "rev-parse" in args else "refs/heads/main" if "symbolic-ref" in args
                      else "replace test" if "--dry-run" in args else "")
            return subprocess.CompletedProcess(args, int(args[-1] == "--check-only" and
                                                         len(calls.call_args_list) == 3), output, "")
        with patch.object(worker.subprocess, "run", side_effect=run) as calls:
            results = worker.execute(payload)
        self.assertTrue(results["repaired"])
        preview, write = [c.args[0] for c in calls.call_args_list[-3:-1]]
        self.assertEqual(calls.call_args_list[-2].kwargs["env"]["PATH"].split(worker.os.pathsep)[0],
                         str(Path("/opt/home-baseline-cli/bin")))
        self.assertIn("--force", preview)
        self.assertIn("--offline-dir", preview)
        self.assertEqual(preview, write + ["--dry-run"])

        with patch.object(worker.subprocess, "run", side_effect=run) as calls:
            results = worker.execute(dict(payload, mode="dry-run", repairDrift=False))
            self.assertEqual(results["records"][0]["repairPreview"]["output"], "replace test")
            self.assertEqual(results["status"], "Blocked")
            self.assertEqual(calls.call_args.args[0][-1], "--dry-run")
        generator = Path("/opt/home-baseline-cli/bin/specify")
        for missing, executable, writable in ((True, True, None), (False, False, None),
                                              (False, True, generator), (False, True, generator.parent),
                                              (False, True, generator.parent.parent)):
            regular.return_value = not missing
            access.side_effect = lambda path, mode: executable if mode == worker.os.X_OK else path == writable
            for mode in ("dry-run", "update"):
                with self.subTest(missing=missing, executable=executable, writable=writable, mode=mode):
                    with patch.object(worker.subprocess, "run", side_effect=run) as calls:
                        result = worker.execute(dict(payload, mode=mode))
                        self.assertEqual(result["records"][0]["reason"], "MissingOrWritablePresetGenerator")
                        self.assertEqual(calls.call_count, 4)
                        self.assertFalse(any("--force" in c.args[0] for c in calls.call_args_list))
        (config / "spec-kit-preset-profiles.json").write_text(json.dumps({
            "profiles": {"standard": {"presetConfig": "scripts/config/other.json"}}}))
        with patch.object(worker.subprocess, "run", side_effect=run) as calls:
            results = worker.execute(payload)
            self.assertEqual(results["records"][0]["reason"], "UnsupportedOfflineRepairProfile")
            self.assertEqual(calls.call_count, 3)

    def test_normalize_parent_preserves_link_checks(self):
        self.assertEqual(repair.normalized(self.cache / "../repo"), self.repo)
        try:
            (self.root / "link").symlink_to(self.cache, target_is_directory=True)
        except OSError:
            self.skipTest("directory symlinks unavailable")
        with self.assertRaises(ValueError):
            repair.normalized(self.root / "link/../repo")

    def test_keyboard_interrupt_retains_original(self):
        name = repair.REGISTRY
        path = self.repo / name
        path.parent.mkdir(parents=True)
        path.write_bytes(b"old")
        with patch.object(repair.os, "link", side_effect=KeyboardInterrupt):
            with self.assertRaises(KeyboardInterrupt):
                repair.publish(self.repo, repair.snapshot(self.repo), {name: (b"new", 0o644)}, lambda: None)
        self.assertEqual((self.repo / ".specify/.preset-repair/old" / name).read_bytes(), b"old")

    def test_collision_at_publication_preserves_both(self):
        name = repair.REGISTRY
        path = self.repo / name
        path.parent.mkdir(parents=True)
        path.write_bytes(b"old")
        def concurrent(source, destination):
            destination.write_bytes(b"concurrent")
            raise FileExistsError()
        with patch.object(repair.os, "link", side_effect=concurrent):
            with self.assertRaises(RuntimeError):
                repair.publish(self.repo, repair.snapshot(self.repo), {name: (b"new", 0o644)}, lambda: None)
        self.assertEqual(path.read_bytes(), b"concurrent")
        self.assertEqual((self.repo / ".specify/.preset-repair/old" / name).read_bytes(), b"old")

    def test_shape_transition_fails_before_publication(self):
        name = repair.REGISTRY
        path = self.repo / name
        path.parent.mkdir(parents=True)
        path.write_bytes(b"old")
        with self.assertRaisesRegex(ValueError, "transition"):
            repair.publish(self.repo, repair.snapshot(self.repo), {name+"/child": (b"x", 0o644)}, lambda: None)
        self.assertEqual(path.read_bytes(), b"old")
        self.assertFalse((self.repo / ".specify/.preset-repair").exists())

    def test_new_checkout_and_existing_index_lock_block(self):
        lock = self.repo / ".git/index.lock"
        with patch.object(repair, "revision", return_value=("new", "main")):
            with self.assertRaisesRegex(ValueError, "Checkout"):
                with repair.checkout_lock(self.repo, ("old", "main")):
                    self.fail()
        self.assertFalse(lock.exists())
        lock.touch()
        with self.assertRaises(FileExistsError):
            with repair.checkout_lock(self.repo, ("new", "main")):
                self.fail()
        self.assertTrue(lock.exists())

    def test_rollback_covers_registry_skills_and_presets(self):
        names = [".specify/presets/.registry", ".agents/skills/speckit-test/SKILL.md",
                 ".specify/presets/first/preset.yml"]
        for name in names:
            path = self.repo / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b"before")
        old = repair.snapshot(self.repo)
        candidate = {name: (b"after", mode) for name, (_, mode) in old.items()}
        candidate[".specify/presets/second/new"] = (b"new", 0o644)
        with self.assertRaisesRegex(RuntimeError, "synthetic"):
            repair.publish(self.repo, old, candidate, lambda: self.fail_review())
        self.assertEqual(old, repair.snapshot(self.repo))
        self.assertFalse((self.repo / ".specify/presets/second").exists())

    def fail_review(self):
        raise RuntimeError("synthetic")

    def test_concurrent_change_preserved(self):
        path = self.repo / ".specify/presets/.registry"
        path.parent.mkdir(parents=True)
        path.write_text("before")
        old = repair.snapshot(self.repo)
        path.write_text("external")
        with self.assertRaises(RuntimeError):
            repair.publish(self.repo, old, {}, lambda: None)
        self.assertEqual(path.read_text(), "external")

    def test_symlink_parent(self):
        try:
            (self.repo / ".specify").symlink_to(self.cache, target_is_directory=True)
        except OSError:
            self.skipTest("directory symlinks unavailable")
        with self.assertRaises(ValueError):
            repair.snapshot(self.repo)


if __name__ == "__main__":
    unittest.main()
