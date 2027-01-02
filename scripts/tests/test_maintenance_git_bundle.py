"""Bundle security/round-trip fixtures: local temporary Git only, no provider access."""
import copy
import datetime
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch
import uuid

MODULE = Path(__file__).resolve().parents[1] / "lib/maintenance_git_bundle.py"
spec = importlib.util.spec_from_file_location("maintenance_git_bundle", MODULE)
bundle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bundle)


class BundleTests(unittest.TestCase):
    def test_git_transaction_stdin_is_utf8_bytes_without_crlf_translation(self):
        with patch.object(bundle.shutil, "which", return_value="/trusted/git"), \
                patch.object(bundle.subprocess, "run", return_value=subprocess.CompletedProcess([], 0, b"commit: ok\n", b"")) as run:
            output = bundle.git_command(Path("/fresh/repo"), ["update-ref", "--stdin"], input="start\ncommit\n")
            self.assertEqual(run.call_args.kwargs["input"], b"start\ncommit\n")
            self.assertFalse(run.call_args.kwargs["text"])
            self.assertEqual(output, "commit: ok\n")

    def test_remote_mismatch_and_auth_failure_do_not_leak_or_mutate(self):
        with tempfile.TemporaryDirectory() as tmp:
            target, artifact, snapshot, info, run, _ = self.fixture(Path(tmp).resolve())
            before = self.git(target, "show-ref")
            self.git(target, "remote", "set-url", "origin", "https://github.com/hindermath/other.git")
            with self.assertRaisesRegex(bundle.BundleError, "origin"):
                bundle.import_bundle(target, artifact, snapshot, info, run)
            self.assertEqual(before, self.git(target, "show-ref"))
        with patch.object(bundle.shutil, "which", side_effect=lambda name: "/trusted/" + name), \
                patch.object(bundle.subprocess, "run", return_value=subprocess.CompletedProcess([], 1, b"", b"Authentication failed; timeout; secret-token")) as run:
            with self.assertRaises(bundle.BundleError) as failure:
                bundle.git_command(Path("/fresh/bare.git"), ["fetch", "https://github.com/hindermath/fixture.git"], network=True)
            self.assertEqual(run.call_count, 1)
            self.assertNotIn("secret-token", str(failure.exception))

    def test_temporary_network_errors_retry_host_reads_only(self):
        reset = subprocess.CompletedProcess([], 128, b"", b"fatal: HTTP/2 stream 1 was not closed cleanly")
        success = subprocess.CompletedProcess([], 0, b"snapshot\n", b"")
        with patch.object(bundle.shutil, "which", side_effect=lambda name: "/trusted/" + name), \
                patch.object(bundle.time, "sleep") as sleep, \
                patch.object(bundle.subprocess, "run", side_effect=[reset, subprocess.TimeoutExpired([], 300), success]) as run:
            self.assertEqual(bundle.git_command(Path("/fresh/bare.git"), ["ls-remote", "canonical"], network=True), "snapshot\n")
            self.assertEqual(run.call_count, 3)
            self.assertEqual([call.args for call in sleep.call_args_list], [(1,), (2,)])
        with patch.object(bundle.shutil, "which", return_value="/trusted/git"), \
                patch.object(bundle.time, "sleep") as sleep, \
                patch.object(bundle.subprocess, "run", return_value=reset) as run:
            with self.assertRaisesRegex(bundle.BundleError, r"temporary network failure \(3 attempt\(s\)\)"):
                bundle.git_command(Path("/fresh/bare.git"), ["fetch", "canonical"], network=True)
            self.assertEqual(run.call_count, 3)
            sleep.reset_mock()
            run.reset_mock()
            with self.assertRaisesRegex(bundle.BundleError, "command failed"):
                bundle.git_command(Path("/target"), ["update-ref", "--stdin"])
            self.assertEqual(run.call_count, 1)
            sleep.assert_not_called()

    def test_delegated_classifier_preserves_dirty_feature_and_diverged_targets(self):
        fleet_spec = importlib.util.spec_from_file_location("bundle_test_fleet", MODULE.with_name("agentic_workspace_fleet.py"))
        fleet = importlib.util.module_from_spec(fleet_spec)
        fleet_spec.loader.exec_module(fleet)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            target, artifact, snapshot, info, run, old = self.fixture(root)
            self.git(target, "remote", "set-url", "origin", info["remote"])
            bundle.import_bundle(target, artifact, snapshot, info, run)
            descriptor = {**info, "path": "Projects/repo", "kind": "git-repository", "maintenanceClass": "canonical-fleet"}
            class Router:
                bundle_mode = "update"
                def mapping(self, path):
                    return (str(root), str(target))
                def bundle_snapshot(self, path):
                    return snapshot
                def request(self, path, action):
                    if action != "probe":
                        raise AssertionError(action)
                    return {"exists": True, "directory": True, "git": True}
                def git(self, path, arguments):
                    try:
                        output = bundle.git_command(path, list(arguments))
                        return subprocess.CompletedProcess([], 0, output, "")
                    except bundle.BundleError:
                        return subprocess.CompletedProcess([], 1, "", "fixture")
            fleet.EXECUTION_CONTEXTS = Router()
            head = snapshot["refs"]["refs/heads/main"]
            self.git(target, "update-ref", "refs/remotes/origin/main", old)
            for read_mode in ("check-only", "dry-run"):
                fleet.EXECUTION_CONTEXTS.bundle_mode = read_mode
                result = fleet.classify_repository(descriptor, target, read_mode)
                self.assertEqual(result["status"], "BEHIND")
                self.assertEqual(result["defaultBranchEvidence"]["remoteCommit"], head)
                self.assertEqual(result["defaultBranchEvidence"]["trackingCommit"], old)
                self.assertEqual(self.git(target, "rev-parse", "origin/main"), old)
                snapshot["refs"]["refs/heads/main"] = "1" * 40
                result = fleet.classify_repository(descriptor, target, read_mode)
                self.assertEqual(result["findingCode"], "RemoteSnapshotPending")
                self.assertNotEqual(result["result"], "Pass")
                snapshot["refs"]["refs/heads/main"] = head
            self.git(target, "update-ref", "refs/remotes/origin/main", head)
            fleet.EXECUTION_CONTEXTS.bundle_mode = "update"
            (target / "local.txt").write_text("keep")
            self.assertEqual(fleet.classify_repository(descriptor, target, "update")["status"], "DIRTY")
            self.assertEqual(self.git(target, "rev-parse", "HEAD"), old)
            (target / "local.txt").unlink()
            self.git(target, "checkout", "-b", "feature")
            self.assertEqual(fleet.classify_repository(descriptor, target, "update")["status"], "BRANCH_MISMATCH")
            self.git(target, "checkout", "main")
            (target / "local.txt").write_text("local commit")
            self.git(target, "add", "local.txt")
            self.git(target, "commit", "-m", "local work")
            local = self.git(target, "rev-parse", "HEAD")
            self.assertEqual(fleet.classify_repository(descriptor, target, "update")["status"], "DIVERGED")
            self.assertEqual(self.git(target, "rev-parse", "HEAD"), local)

    def test_download_uses_fresh_bare_repo_and_detects_remote_change(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            _, _, _, info, run_id, _ = self.fixture(root)
            original = bundle.git_command
            network_calls = []
            def fixture_command(repo, arguments, *, network=False, input=None):
                if not network:
                    return original(repo, arguments, input=input)
                network_calls.append((repo, arguments))
                args = [str(root / "upstream") if arg == info["remote"] else arg for arg in arguments]
                return self.git(repo, *args) + "\n"
            workspace = root / "transport"
            workspace.mkdir()
            with patch.object(bundle, "git_command", side_effect=fixture_command):
                artifact, snapshot = bundle.download(info, run_id, workspace)
            self.assertTrue(artifact.is_file())
            self.assertTrue(all(repo == workspace / "objects.git" for repo, _ in network_calls))
            self.assertEqual([args[0] for _, args in network_calls], ["fetch", "ls-remote"])
            self.assertEqual(snapshot["url"], info["remote"])
            self.assertEqual(set(snapshot["refs"]), {"refs/heads/main", "refs/heads/release"})
            self.assertFalse((workspace / "objects.git/README.md").exists())
            second = root / "second"
            second.mkdir()
            def moving(repo, arguments, *, network=False, input=None):
                if network and arguments[:2] == ["ls-remote", "--symref"]:
                    return "a" * 40 + "\trefs/heads/main\n"
                return fixture_command(repo, arguments, network=network, input=input)
            with patch.object(bundle, "git_command", side_effect=moving), self.assertRaisesRegex(bundle.BundleError, "Remote changed"):
                bundle.download(info, run_id, second)
            third = root / "third"
            third.mkdir()
            def wrong_head(repo, arguments, *, network=False, input=None):
                result = fixture_command(repo, arguments, network=network, input=input)
                return result.replace("ref: refs/heads/main\tHEAD", "ref: refs/heads/release\tHEAD")
            with patch.object(bundle, "git_command", side_effect=wrong_head), self.assertRaisesRegex(bundle.BundleError, "Default branch|default branch"):
                bundle.download(info, run_id, third)

    def test_symbolic_tracking_ref_cannot_overwrite_local_branch(self):
        with tempfile.TemporaryDirectory() as tmp:
            target, artifact, snapshot, info, run, old = self.fixture(Path(tmp).resolve())
            self.git(target, "symbolic-ref", "refs/remotes/origin/main", "refs/heads/main")
            with self.assertRaisesRegex(bundle.BundleError, "symbolic"):
                bundle.import_bundle(target, artifact, snapshot, info, run)
            self.assertEqual(self.git(target, "rev-parse", "HEAD"), old)

    def git(self, root, *args):
        command = ["git", "-c", "core.fsmonitor=false", "-c", "core.hooksPath=" + os.devnull,
                   "-c", "protocol.file.allow=always", "-c", "user.name=Fixture",
                   "-c", "user.email=fixture@example.invalid"]
        return subprocess.run([*command, "-C", str(root), *args], check=True,
                              capture_output=True, text=True, env=bundle.isolated_env()).stdout.strip()

    def fixture(self, root):
        upstream, target = root / "upstream", root / "target"
        upstream.mkdir()
        self.git(upstream, "init", "-b", "main")
        (upstream / "README.md").write_text("base\n")
        self.git(upstream, "add", "README.md")
        self.git(upstream, "commit", "-m", "base")
        self.git(root, "clone", str(upstream), str(target))
        old = self.git(target, "rev-parse", "HEAD")
        self.git(upstream, "branch", "release")
        (upstream / "README.md").write_text("updated\n")
        self.git(upstream, "commit", "-am", "update")
        artifact = root / "snapshot.bundle"
        self.git(upstream, "bundle", "create", str(artifact), "refs/heads/main", "refs/heads/release")
        target_info = {"id": "fixture", "remote": "https://github.com/hindermath/fixture.git", "defaultBranch": "main"}
        self.git(target, "remote", "set-url", "origin", target_info["remote"])
        run_id = str(uuid.uuid4())
        snapshot = {"schemaVersion": 1, "runId": run_id, "targetId": "fixture",
                    "url": target_info["remote"], "defaultBranch": "main",
                    "refs": bundle.parse_refs(self.git(upstream, "bundle", "list-heads", str(artifact))),
                    "createdAt": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                    "bundleSha256": hashlib.sha256(artifact.read_bytes()).hexdigest()}
        return target, artifact, snapshot, target_info, run_id, old

    def sync_fixture(self, root):
        repo, artifact, snapshot, target, run, old = self.fixture(root)
        target.update(path="Projects/target", active=True, kind="git-repository")
        config = root / "scripts/config"
        config.mkdir(parents=True)
        (config / "agentic-workspace-fleet.json").write_text(json.dumps({"targets": [target]}))
        payload = dict(source=str(root), root=str(root), repository=str(repo), target=target,
                       snapshot=snapshot, runId=run, stage="verify", dryRun=True)
        return repo, artifact, payload, old

    def sync(self, artifact, payload, **changes):
        return bundle.receive_git_sync({**payload, **changes}, io.BytesIO(artifact.read_bytes()))

    def test_sync_quarantine_fast_forward_and_repeat(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo, artifact, payload, old = self.sync_fixture(Path(tmp).resolve())
            head = payload["snapshot"]["refs"]["refs/heads/main"]
            self.git(repo, "branch", "keep")
            self.git(repo, "tag", "keep")
            self.git(repo, "update-ref", "refs/remotes/origin/stale", old)
            before = self.git(repo, "show-ref"), (repo / ".git/index").read_bytes()
            self.assertEqual(self.sync(artifact, payload),
                             dict(status="Verified", before=old, head=head, tracking=old))
            self.assertEqual(before, (self.git(repo, "show-ref"), (repo / ".git/index").read_bytes()))
            with self.assertRaises(subprocess.CalledProcessError):
                self.git(repo, "cat-file", "-e", head)
            for previous in (old, head):
                result = self.sync(artifact, payload, stage="apply", dryRun=False, expectedBefore=previous)
                self.assertEqual(result, dict(status="Synced", before=previous, head=head, tracking=head))
                self.assertEqual(self.git(repo, "rev-list", "--left-right", "--count", "HEAD...origin/main"), "0\t0")
                self.assertEqual((repo / "README.md").read_text(), "updated\n")
                for ref in ("refs/remotes/origin/stale", "refs/heads/keep", "refs/tags/keep"):
                    self.assertEqual(self.git(repo, "rev-parse", ref), old)

    @unittest.skipUnless(os.name == "posix", "POSIX symlink fixture")
    def test_sync_refuses_linked_pack_directory_before_import(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            repo, artifact, payload, old = self.sync_fixture(root)
            pack = repo / ".git/objects/pack"
            destination = root / "outside"
            pack.rename(destination)
            pack.symlink_to(destination, target_is_directory=True)
            initial = list(destination.iterdir())
            for stage in ("verify", "apply"):
                with self.assertRaisesRegex(bundle.BundleError, "Linked Git metadata"):
                    self.sync(artifact, payload, stage=stage, dryRun=stage == "verify", expectedBefore=old)
            self.assertEqual(list(destination.iterdir()), initial)
            self.assertEqual(self.git(repo, "rev-parse", "HEAD"), old)

    def test_sync_clone_only_into_free_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo, artifact, payload, _ = self.sync_fixture(Path(tmp).resolve())
            repo.rename(repo.parent / "other")
            self.assertIsNone(self.sync(artifact, payload)["before"])
            self.assertFalse(repo.exists())
            repo.mkdir()
            (repo / "mine").write_text("keep")
            with self.assertRaises(bundle.BundleError):
                self.sync(artifact, payload, stage="apply", dryRun=False, expectedBefore=None)
            self.assertEqual((repo / "mine").read_text(), "keep")
            (repo / "mine").unlink()
            result = self.sync(artifact, payload, stage="apply", dryRun=False, expectedBefore=None)
            self.assertIsNone(result["before"])
            self.assertEqual(self.git(repo, "rev-parse", "HEAD"), result["head"])
            self.assertEqual(self.git(repo, "rev-parse", "--abbrev-ref", "@{upstream}"), "origin/main")
            self.assertEqual(self.git(repo, "remote", "get-url", "origin"), payload["target"]["remote"])
            self.assertEqual((repo / "README.md").read_text(), "updated\n")

    def test_sync_rejects_bad_stage_identity_and_changed_checkout(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo, artifact, payload, old = self.sync_fixture(Path(tmp).resolve())
            before = self.git(repo, "show-ref")
            for changes in (dict(stage="apply"), dict(stage="other"), dict(dryRun=False),
                            dict(stage="apply", dryRun=False), dict(stage="apply", dryRun=False, expectedBefore=None),
                            dict(repository=str(repo.parent)), dict(target={**payload["target"], "path": "Other/target"})):
                with self.subTest(changes=changes), self.assertRaises(bundle.BundleError):
                    self.sync(artifact, payload, **changes)
            (repo / "README.md").write_text("user work")
            with self.assertRaisesRegex(bundle.BundleError, "Unclean"):
                self.sync(artifact, payload, stage="apply", dryRun=False, expectedBefore=old)
            self.assertEqual(self.git(repo, "show-ref"), before)
            self.assertEqual((repo / "README.md").read_text(), "user work")
            self.git(repo, "commit", "-am", "local")
            with self.assertRaisesRegex(bundle.BundleError, "merge-base"):
                self.sync(artifact, payload)
            self.assertEqual(self.git(repo, "rev-parse", "origin/main"), old)

    def test_sync_rejects_unsafe_checkout_before_import(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo, artifact, payload, old = self.sync_fixture(Path(tmp).resolve())
            self.git(repo, "switch", "-c", "feature", "--track", "origin/main")
            with self.assertRaisesRegex(bundle.BundleError, "branch"):
                self.sync(artifact, payload)
            self.git(repo, "switch", "main")
            self.git(repo, "config", "filter.untrusted.smudge", "false")
            with self.assertRaisesRegex(bundle.BundleError, "configuration"):
                self.sync(artifact, payload)
            self.git(repo, "config", "--unset", "filter.untrusted.smudge")
            self.git(repo, "remote", "set-url", "origin", "https://github.com/hindermath/other.git")
            with self.assertRaisesRegex(bundle.BundleError, "origin"):
                self.sync(artifact, payload)
            self.assertEqual(self.git(repo, "rev-parse", "HEAD"), old)
            other = repo.rename(repo.parent / "other")
            repo.symlink_to(other, target_is_directory=True)
            with self.assertRaisesRegex(bundle.BundleError, "path"):
                self.sync(artifact, payload)

    def test_sync_l1_cannot_write_into_l2(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo, artifact, payload, _ = self.sync_fixture(Path(tmp).resolve())
            payload["root"] = str(repo)
            payload["target"]["path"] = "Projects"
            entries = [payload["target"], dict(payload["target"], path="Projects/Readme.md", id="child")]
            (repo.parent / "scripts/config/agentic-workspace-fleet.json").write_text(json.dumps({"targets": entries}))
            with self.assertRaisesRegex(bundle.BundleError, "nested"):
                self.sync(artifact, payload)

    def test_sync_blocks_symbolic_local_branch_and_ignored_collisions(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            repo, artifact, payload, old = self.sync_fixture(root)
            self.git(repo, "branch", "keep")
            self.git(repo, "symbolic-ref", "refs/heads/main", "refs/heads/keep")
            with self.assertRaisesRegex(bundle.BundleError, "branch"):
                self.sync(artifact, payload)
            self.git(repo, "update-ref", "--no-deref", "refs/heads/main", old)
            (repo / ".git/info/exclude").write_text("notes.txt\n")
            (repo / "notes.txt").write_text("mine")
            upstream = root / "upstream"
            (upstream / "notes.txt").write_text("theirs")
            self.git(upstream, "add", "notes.txt")
            self.git(upstream, "commit", "-m", "additional file")
            self.git(upstream, "bundle", "create", str(artifact), "refs/heads/main", "refs/heads/release")
            payload["snapshot"].update(refs=bundle.parse_refs(self.git(upstream, "bundle", "list-heads", str(artifact))),
                                       bundleSha256=hashlib.sha256(artifact.read_bytes()).hexdigest())
            with self.assertRaisesRegex(bundle.BundleError, "overlaps"):
                self.sync(artifact, payload)
            self.assertEqual(self.git(repo, "rev-parse", "origin/main"), old)
            self.assertEqual((repo / "notes.txt").read_text(), "mine")

    def test_sync_distinguishes_ignored_ancestor_from_tracked_file_to_directory(self):
        for tracked in (False, True):
            with self.subTest(tracked=tracked), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp).resolve()
                repo, artifact, payload, old = self.sync_fixture(root)
                upstream = root / "upstream"
                name = "README.md" if tracked else "vendor"
                if tracked:
                    (upstream / name).unlink()
                else:
                    (repo / ".git/info/exclude").write_text("vendor\n")
                    (repo / name).write_text("personal")
                (upstream / name).mkdir()
                (upstream / name / "lib.c").write_text("incoming")
                self.git(upstream, "add", "-A")
                self.git(upstream, "commit", "-m", "nested file")
                self.git(upstream, "bundle", "create", str(artifact), "refs/heads/main", "refs/heads/release")
                payload["snapshot"].update(
                    refs=bundle.parse_refs(self.git(upstream, "bundle", "list-heads", str(artifact))),
                    bundleSha256=hashlib.sha256(artifact.read_bytes()).hexdigest())
                apply = dict(stage="apply", dryRun=False, expectedBefore=old)
                if tracked:
                    self.assertEqual(self.sync(artifact, payload)["status"], "Verified")
                    self.assertEqual(self.sync(artifact, payload, **apply)["status"], "Synced")
                    self.assertEqual((repo / name / "lib.c").read_text(), "incoming")
                else:
                    for changes in ({}, apply):
                        with self.assertRaisesRegex(bundle.BundleError, "overlaps"):
                            self.sync(artifact, payload, **changes)
                    self.assertEqual((repo / name).read_text(), "personal")
                    self.assertEqual(self.git(repo, "rev-parse", "origin/main"), old)

    def test_roundtrip_tracks_heads_prunes_only_tracking_and_fast_forwards(self):
        with tempfile.TemporaryDirectory() as tmp:
            target, artifact, snapshot, info, run, old = self.fixture(Path(tmp).resolve())
            self.git(target, "branch", "keep-local")
            self.git(target, "tag", "keep-tag")
            self.git(target, "update-ref", "refs/remotes/origin/stale", old)
            bundle.import_bundle(target, artifact, snapshot, info, run)
            self.assertEqual(self.git(target, "rev-parse", "HEAD"), old)
            self.assertEqual(self.git(target, "rev-parse", "origin/main"), snapshot["refs"]["refs/heads/main"])
            refs = self.git(target, "for-each-ref", "--format=%(refname)").splitlines()
            self.assertIn("refs/heads/keep-local", refs)
            self.assertIn("refs/tags/keep-tag", refs)
            self.assertIn("refs/remotes/origin/release", refs)
            self.assertNotIn("refs/remotes/origin/stale", refs)
            bundle.git_command(target, ["merge", "--ff-only", snapshot["refs"]["refs/heads/main"]])
            self.assertEqual(self.git(target, "rev-list", "--left-right", "--count", "HEAD...origin/main"), "0\t0")

    def test_preview_leaves_refs_index_and_worktree_unchanged(self):
        with tempfile.TemporaryDirectory() as tmp:
            target, artifact, snapshot, info, run, _ = self.fixture(Path(tmp).resolve())
            before = (self.git(target, "show-ref"), (target / ".git/index").read_bytes(), (target / "README.md").read_bytes())
            bundle.import_bundle(target, artifact, snapshot, info, run, dry_run=True)
            self.assertEqual(before, (self.git(target, "show-ref"), (target / ".git/index").read_bytes(), (target / "README.md").read_bytes()))

    def test_rejects_tampering_wrong_target_refs_run_missing_main_and_stale_time(self):
        with tempfile.TemporaryDirectory() as tmp:
            target, artifact, snapshot, info, run, _ = self.fixture(Path(tmp).resolve())
            cases = [{"targetId": "other"}, {"runId": str(uuid.uuid4())}, {"bundleSha256": "0" * 64},
                     {"refs": {"refs/heads/other": "a" * 40}},
                     {"refs": {**snapshot["refs"], "refs/heads/unexpected": "a" * 40}},
                     {"createdAt": "2000-01-01T00:00:00+00:00"},
                     {"refs": {"refs/heads/../escape": "a" * 40}}]
            before = self.git(target, "show-ref")
            for changes in cases:
                with self.subTest(changes=changes), self.assertRaises((bundle.BundleError, ValueError)):
                    bundle.import_bundle(target, artifact, {**snapshot, **changes}, info, run)
            artifact.write_bytes(artifact.read_bytes() + b"tampered")
            with self.assertRaisesRegex(bundle.BundleError, "digest"):
                bundle.import_bundle(target, artifact, snapshot, info, run)
            self.assertEqual(before, self.git(target, "show-ref"))

    def test_hooks_credentials_and_url_rewrites_cannot_launch_during_import(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            target, artifact, snapshot, info, run, _ = self.fixture(root)
            marker = root / "executed"
            hook_dir = root / "hooks"
            hook_dir.mkdir()
            for name in ("reference-transaction", "post-merge"):
                hook = hook_dir / name
                hook.write_text("#!/bin/sh\ntouch '" + str(marker) + "'\n")
                hook.chmod(0o755)
            self.git(target, "config", "core.hooksPath", str(hook_dir))
            self.git(target, "config", "credential.helper", "!touch '" + str(marker) + "'")
            self.git(target, "config", "url.ext::touch.insteadOf", "/")
            (target / ".gitmodules").write_text("[submodule \"bad\"]\npath=bad\nurl=ext::touch marker\n")
            bundle.import_bundle(target, artifact, snapshot, info, run)
            self.assertFalse(marker.exists())

    def test_host_environment_and_command_are_isolated(self):
        with patch.dict(os.environ, {"GH_TOKEN": "fixture-token", "GIT_CONFIG_PARAMETERS": "injected",
                                     "GIT_ALTERNATE_OBJECT_DIRECTORIES": "/unsafe", "GIT_SSH_COMMAND": "injected"}), \
                patch.object(bundle.shutil, "which", side_effect=lambda name: "/trusted/" + name), \
                patch.object(bundle.subprocess, "run", return_value=subprocess.CompletedProcess([], 0, "", "")) as run:
            bundle.git_command(Path("/fresh/bare.git"), ["fetch", "https://github.com/hindermath/fixture.git"], network=True)
            command = run.call_args.args[0]
            env = run.call_args.kwargs["env"]
            self.assertNotIn("GH_TOKEN", env)
            self.assertNotIn("GIT_CONFIG_PARAMETERS", env)
            self.assertNotIn("GIT_ALTERNATE_OBJECT_DIRECTORIES", env)
            self.assertEqual(env["GIT_CONFIG_GLOBAL"], os.devnull)
            self.assertIn("protocol.allow=never", command)
            self.assertIn("protocol.https.allow=always", command)
            self.assertIn("credential.helper=!/trusted/gh auth git-credential", command)
            self.assertNotIn("fixture-token", str(command))

    def test_canonical_urls_and_refs_reject_transport_injection(self):
        for url in ("file:///tmp/repo", "https://github.com/other/repo.git", "ext::bad",
                    "https://github.com/hindermath/repo.git?token=secret", "https://evil.invalid/repo.git"):
            with self.subTest(url=url), self.assertRaises(bundle.BundleError):
                bundle.canonical_url({"id": "fixture", "remote": url, "defaultBranch": "main"})
        for ref in ("refs/tags/v1", "refs/heads/-unsafe", "refs/heads/a.lock", "refs/heads/a..b", "refs/heads/a\nb"):
            self.assertFalse(bundle.valid_ref(ref))


if __name__ == "__main__":
    unittest.main()
