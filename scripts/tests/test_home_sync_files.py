#!/usr/bin/env python3
"""Validate Home Sync v2 selection, migration, and conflict behavior."""

from __future__ import annotations

import hashlib
import json
import os
import shutil
from pathlib import Path
import subprocess
import tempfile
import unittest


HELPER = Path(__file__).resolve().parents[1] / "lib" / "home-sync-files.py"
REPOSITORY = Path(__file__).resolve().parents[2]


def identity(path: Path) -> dict[str, str]:
    return {"sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "mode": "100644"}


class HomeSyncFilesTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.repository = self.root / "source"
        self.home = self.root / "home"
        self.repository.mkdir()
        self.home.mkdir()
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=self.repository, check=True)
        subprocess.run(["git", "config", "user.name", "Home Sync Test"], cwd=self.repository, check=True)
        subprocess.run(["git", "config", "user.email", "home-sync@example.invalid"], cwd=self.repository, check=True)
        (self.repository / "runtime.txt").write_text("runtime\n", encoding="utf-8")
        (self.repository / "source-only.txt").write_text("source only\n", encoding="utf-8")
        subprocess.run(["git", "add", "."], cwd=self.repository, check=True)
        subprocess.run(["git", "commit", "-q", "-m", "fixture"], cwd=self.repository, check=True)
        self.manifest = self.root / "manifest.json"
        self.state = self.home / ".home-baseline" / "home-sync-state.json"
        self.result = self.home / ".home-baseline" / "home-sync-result.json"
        self.write_manifest()

    def tearDown(self) -> None:
        self.temporary.cleanup()

    @staticmethod
    def selector(root_files: list[str]) -> dict[str, object]:
        return {
            "rootFiles": root_files,
            "rootGlobs": [],
            "trackedPrefixes": [],
            "trackedGlobs": [],
            "excludePaths": [],
            "excludePrefixes": [],
            "excludeGlobs": [],
        }

    def write_manifest(self, legacy_cleanup: list[str] | None = None) -> None:
        value = {
            "schemaVersion": 2,
            "retiredPathPolicy": "preserve",
            "homeRuntime": self.selector(["runtime.txt"]),
            "sourceOnly": self.selector(["source-only.txt"]),
            "machineLocal": self.selector([]),
            "legacyCleanupPaths": legacy_cleanup or [],
        }
        self.manifest.write_text(json.dumps(value), encoding="utf-8")

    def run_sync(self, *mode: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [
                "python3",
                str(HELPER),
                "sync",
                "--repo",
                str(self.repository),
                "--home",
                str(self.home),
                "--manifest",
                str(self.manifest),
                "--state",
                str(self.state),
                "--result",
                str(self.result),
                *mode,
            ],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )

    @unittest.skipIf(os.name == "nt", "Run host CLIs on macOS and Linux")
    def test_commit_recovers_previous_sync_without_touching_unrelated_index(self) -> None:
        for name in ("sync-home.sh", "sync-home.ps1", "lib/home-sync-files.py",
                     "lib/windows-maintenance-hardening.psm1"):
            target = self.repository / "scripts" / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REPOSITORY / "scripts" / name, target)
        config = self.repository / "scripts/config/home-sync-manifest.json"
        config.parent.mkdir()
        shutil.copyfile(self.manifest, config)

        def git(*args: str) -> str:
            return subprocess.check_output(["git", *args], cwd=self.home, env=env, text=True).strip()

        commands = [["bash", "scripts/sync-home.sh", "--no-pull"]]
        if shutil.which("pwsh"):
            commands.append(["pwsh", "-NoProfile", "-File", "scripts/sync-home.ps1", "-NoPull"])
        for command in commands:
            with self.subTest(shell=command[0]):
                self.home = self.root / command[0]
                self.home.mkdir()
                env = dict(os.environ, HOME=str(self.home))
                git("init", "-q")
                git("config", "--global", "user.name", "Home Sync Test")
                git("config", "--global", "user.email", "home-sync@example.invalid")

                def sync(*args: str, expected: int = 0) -> str:
                    result = subprocess.run(command + list(args), cwd=self.repository, env=env,
                                            capture_output=True, text=True)
                    self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
                    return result.stdout

                source = self.repository / "runtime.txt"
                source.write_text("old\n")
                sync()
                source.write_text("runtime\n")
                (self.home / "private.txt").write_text("private\n")
                git("add", "private.txt")
                before = git("rev-parse", "HEAD")
                sync("--no-commit" if command[0] == "bash" else "-NoCommit")
                self.assertEqual(git("rev-parse", "HEAD"), before)
                self.assertEqual((self.home / "runtime.txt").read_text(), "runtime\n")
                check = "--check-only" if command[0] == "bash" else "-CheckOnly"
                self.assertIn("[COMMIT] runtime.txt", sync(check, expected=1))
                sync()
                self.assertEqual(git("diff", "--name-only", "HEAD^", "HEAD"), "runtime.txt")
                self.assertEqual(git("diff", "--cached", "--name-only"), "private.txt")
                sync(check)
                result = json.loads((self.home / ".home-baseline/home-sync-result.json").read_text())
                self.assertEqual(result["changedPaths"], [])
                self.assertEqual(result["commitPaths"], ["runtime.txt"])

    def test_pending_commit_preserves_distinct_staged_content(self) -> None:
        subprocess.run(["git", "init", "-q"], cwd=self.home, check=True)
        target = self.home / "runtime.txt"
        target.write_text("staged\n")
        subprocess.run(["git", "add", "runtime.txt"], cwd=self.home, check=True)
        target.write_text("runtime\n")
        result = self.run_sync()
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("home-index-conflict", result.stdout)
        self.assertFalse(self.state.exists())
        self.assertEqual(subprocess.check_output(["git", "show", ":runtime.txt"], cwd=self.home), b"staged\n")
        self.assertEqual(self.run_sync("--runtime-only", "--check-only").returncode, 0)

    def test_initial_sync_copies_only_home_runtime(self) -> None:
        completed = self.run_sync()
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual((self.home / "runtime.txt").read_text(encoding="utf-8"), "runtime\n")
        self.assertFalse((self.home / "source-only.txt").exists())
        state = json.loads(self.state.read_text(encoding="utf-8"))
        self.assertEqual(state["schemaVersion"], 2)
        self.assertEqual(state["manifestSchemaVersion"], 2)
        self.assertEqual(set(state["files"]), {"runtime.txt"})

    def test_statistics_pilot_commands_stay_out_of_home_runtime(self) -> None:
        # The optional pilot must not acquire a Home-wide command surface.
        manifest_path = REPOSITORY / "scripts" / "config" / "home-sync-manifest.json"
        self.manifest.write_text(manifest_path.read_text(encoding="utf-8"), encoding="utf-8")
        pilot_paths = []
        for action in ("init", "status", "update"):
            pilot_paths.extend([
                f".agents/skills/speckit-statistics-{action}/SKILL.md",
                f".claude/skills/speckit-statistics-{action}/SKILL.md",
                f".claude/commands/speckit.statistics-{action}.md",
                f".opencode/command/speckit.statistics-{action}.md",
            ])
        retained = ".agents/skills/speckit-specify/SKILL.md"
        for relative in [*pilot_paths, retained]:
            path = self.repository / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("fixture command\n", encoding="utf-8")
        subprocess.run(["git", "add", "."], cwd=self.repository, check=True)
        completed = self.run_sync()
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertTrue((self.home / retained).is_file())
        state = json.loads(self.state.read_text(encoding="utf-8"))
        for relative in pilot_paths:
            self.assertFalse((self.home / relative).exists(), relative)
            self.assertNotIn(relative, state["files"])

    def test_canonical_stats_history_remains_local_and_ignored(self) -> None:
        for name in ("STATS.md", "STATS-archive-2026.md", "STATS-archive-2027.md"):
            with self.subTest(name=name):
                ignored = subprocess.run(
                    ["git", "check-ignore", "--quiet", "--no-index", "--", name],
                    cwd=REPOSITORY,
                    check=False,
                )
                self.assertEqual(ignored.returncode, 0, f"{name} must remain local and ignored")

        manifest_path = REPOSITORY / "scripts" / "config" / "home-sync-manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

        self.assertIn("STATS.md", manifest["machineLocal"]["rootFiles"])
        self.assertNotIn("STATS.md", manifest["homeRuntime"]["rootFiles"])

    def test_agent_allowlist_controls_new_files_in_home_and_source(self) -> None:
        allowed = {
            ".agents/skills/speckit-plan/SKILL.md",
            ".claude/skills/speckit-constitution-review/SKILL.md",
            ".claude/commands/speckit.plan.md",
            ".opencode/command/speckit.git.commit.md",
            ".github/agents/speckit.plan.agent.md",
            ".github/prompts/speckit.plan.prompt.md",
            ".github/agents/copilot-instructions.md",
            ".github/copilot-instructions.md",
            ".github/workflows/check.yml",
            "scripts/templates/.github/agents/custom.agent.md",
        }
        local = {
            ".agents/skills/synced/example/SKILL.md",
            ".agents/skills/microsoft-foundry/SKILL.md",
            ".agents/skills/speckit-plan/cache.json",
            ".agents/skills.disabled/speckit-plan/SKILL.md",
            ".agents/.skill-lock.json",
            ".claude/skills/synced/account/SKILL.md",
            ".claude/skills/external/SKILL.md",
            ".claude/skills/speckit-test/session.json",
            ".claude/commands/local.md",
            ".claude/commands/cache/speckit.plan.md",
            ".opencode/command/local.md",
            ".opencode/command/speckit.cache.md/state.json",
            ".claude/skills/speckit-extra/SKILL.md/cache.json",
            ".opencode/command/cache/speckit.plan.md",
            ".opencode/node_modules/pkg/README.md",
            ".github/skills/synced/example/SKILL.md",
            ".github/agents/custom.agent.md",
            ".github/prompts/local.prompt.md",
            ".gemini/commands/speckit.plan.toml",
            ".codex/skills/synced/example/SKILL.md",
        }
        shutil.copyfile(REPOSITORY / ".gitignore", self.repository / ".gitignore")
        for path in allowed | local:
            target = self.repository / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text("fixture\n", encoding="utf-8")
        visible = subprocess.check_output(
            ["git", "-c", f"core.excludesFile={os.devnull}", "ls-files", "--others", "--exclude-standard"],
            cwd=self.repository, text=True,
        ).splitlines()
        self.assertEqual(set(visible), allowed | {".gitignore"})

    def test_agent_allowlist_keeps_tracked_spec_kit_integrations_visible(self) -> None:
        paths = subprocess.check_output([
            "git", "ls-files", "-z", "--", ".agents/skills/speckit-*", ".claude/skills/speckit-*",
            ".claude/commands", ".opencode/command", ".github/agents", ".github/prompts",
        ], cwd=REPOSITORY)
        self.assertTrue(paths)
        result = subprocess.run(
            ["git", "check-ignore", "--no-index", "--stdin", "-z"],
            cwd=REPOSITORY, input=paths, capture_output=True,
        )
        self.assertEqual(result.returncode, 1, result.stdout or result.stderr)

    def test_gitignore_source_update_is_not_a_local_stats_conflict(self) -> None:
        canonical_ignore = "/*\n/.*\n!.gitignore\n"
        (self.repository / ".gitignore").write_text(canonical_ignore, encoding="utf-8")
        subprocess.run(["git", "add", ".gitignore"], cwd=self.repository, check=True)
        subprocess.run(["git", "commit", "-q", "-m", "manage gitignore"], cwd=self.repository, check=True)
        manifest = json.loads(self.manifest.read_text(encoding="utf-8"))
        manifest["homeRuntime"] = self.selector(["runtime.txt", ".gitignore"])
        self.manifest.write_text(json.dumps(manifest), encoding="utf-8")

        self.assertEqual(self.run_sync().returncode, 0)
        (self.home / "STATS.md").write_text("local history\n", encoding="utf-8")
        (self.repository / ".gitignore").write_text(
            canonical_ignore + "# Canonical source update.\n",
            encoding="utf-8",
        )
        subprocess.run(["git", "add", ".gitignore"], cwd=self.repository, check=True)
        subprocess.run(["git", "commit", "-q", "-m", "update gitignore"], cwd=self.repository, check=True)

        checked = self.run_sync("--check-only")
        self.assertEqual(checked.returncode, 1)
        self.assertIn("[COPY] .gitignore (source-updated)", checked.stdout)
        self.assertNotIn("[CONFLICT] .gitignore", checked.stdout)
        self.assertEqual((self.home / "STATS.md").read_text(encoding="utf-8"), "local history\n")

    def test_v1_state_releases_retired_path_without_deleting_it(self) -> None:
        (self.home / "docs").mkdir()
        retired = self.home / "docs" / "old.md"
        retired.write_text("local documentation\n", encoding="utf-8")
        (self.home / "runtime.txt").write_text("runtime\n", encoding="utf-8")
        self.state.parent.mkdir(parents=True)
        self.state.write_text(
            json.dumps(
                {
                    "schemaVersion": 1,
                    "files": {
                        "runtime.txt": identity(self.home / "runtime.txt"),
                        "docs/old.md": identity(retired),
                    },
                }
            ),
            encoding="utf-8",
        )
        original_state = self.state.read_bytes()

        checked = self.run_sync("--check-only")
        self.assertEqual(checked.returncode, 1)
        self.assertIn("[RELEASE] docs/old.md", checked.stdout)
        self.assertEqual(self.state.read_bytes(), original_state)

        completed = self.run_sync()
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(retired.read_text(encoding="utf-8"), "local documentation\n")
        state = json.loads(self.state.read_text(encoding="utf-8"))
        self.assertEqual(set(state["files"]), {"runtime.txt"})
        self.assertEqual(state["releasedPaths"], ["docs/old.md"])
        self.assertEqual(self.run_sync("--check-only").returncode, 0)

        (self.repository / "runtime.txt").write_text("runtime updated\n", encoding="utf-8")
        subprocess.run(["git", "add", "runtime.txt"], cwd=self.repository, check=True)
        subprocess.run(["git", "commit", "-q", "-m", "update runtime"], cwd=self.repository, check=True)
        self.assertEqual(self.run_sync().returncode, 0)
        state = json.loads(self.state.read_text(encoding="utf-8"))
        self.assertEqual(state["releasedPaths"], ["docs/old.md"])

    def test_locally_modified_runtime_file_remains_a_conflict(self) -> None:
        self.assertEqual(self.run_sync().returncode, 0)
        (self.home / "runtime.txt").write_text("local override\n", encoding="utf-8")
        completed = self.run_sync()
        self.assertEqual(completed.returncode, 1)
        self.assertIn("[CONFLICT] runtime.txt", completed.stdout)
        self.assertEqual((self.home / "runtime.txt").read_text(encoding="utf-8"), "local override\n")

    def test_target_parent_cannot_escape_home_through_symlink(self) -> None:
        outside = self.root / "outside"
        outside.mkdir()
        (self.repository / "managed").mkdir()
        (self.repository / "managed" / "runtime.txt").write_text("runtime\n", encoding="utf-8")
        subprocess.run(["git", "add", "."], cwd=self.repository, check=True)
        subprocess.run(["git", "commit", "-q", "-m", "nested runtime"], cwd=self.repository, check=True)
        self.write_manifest()
        manifest = json.loads(self.manifest.read_text(encoding="utf-8"))
        manifest["homeRuntime"]["trackedPrefixes"] = ["managed/"]
        self.manifest.write_text(json.dumps(manifest), encoding="utf-8")
        (self.home / "managed").symlink_to(outside, target_is_directory=True)

        completed = self.run_sync()
        self.assertEqual(completed.returncode, 2)
        self.assertIn("escapes HOME through a symlink", completed.stderr)
        self.assertEqual(list(outside.iterdir()), [])

    def test_explicit_cleanup_rejects_modified_retired_path(self) -> None:
        retired = self.home / "retired.txt"
        retired.write_text("old managed value\n", encoding="utf-8")
        self.state.parent.mkdir(parents=True)
        old_identity = identity(retired)
        self.state.write_text(
            json.dumps({"schemaVersion": 1, "files": {"retired.txt": old_identity}}),
            encoding="utf-8",
        )
        retired.write_text("local override\n", encoding="utf-8")
        self.write_manifest(["retired.txt"])

        completed = self.run_sync()
        self.assertEqual(completed.returncode, 1)
        self.assertIn("legacy-cleanup-locally-modified", completed.stdout)
        self.assertTrue(retired.exists())


if __name__ == "__main__":
    unittest.main()
