#!/usr/bin/env python3
"""Security regressions for canonical toolchain propagation."""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "scripts"
WORKFLOW = ".github/workflows/maintenance-tui.yml"
CASETRACKER_VARIANT = "scripts/variants/secure-casetracker-csharp/" + WORKFLOW
EXECUTION_CONTRACT = "scripts/config/maintenance-execution-contexts.json"


def prepare_source(base: Path) -> Path:
    source = base / "source"
    scripts = source / "scripts"
    lib = scripts / "lib"
    lib.mkdir(parents=True)
    for name in (
        "propagate-agentic-toolchain-maintenance.sh",
        "propagate-agentic-toolchain-maintenance.ps1",
    ):
        shutil.copy2(SCRIPTS / name, scripts / name)
    for name in (
        "secure-development-hardening.sh",
        "managed-file-hardening.psm1",
        "windows-maintenance-hardening.psm1",
    ):
        shutil.copy2(SCRIPTS / "lib" / name, lib / name)
    return source


def prepare_target(base: Path) -> Path:
    target = base / "target"
    target.mkdir()
    (target / "AGENTS.md").write_text("fixture\n", encoding="utf-8")
    subprocess.run(["git", "-C", str(target), "init", "-q"], check=True)
    return target


def commands(source: Path, target: Path, manifest: Path) -> list[list[str]]:
    result = [
        [
            "bash",
            str(source / "scripts/propagate-agentic-toolchain-maintenance.sh"),
            "--repo",
            str(target),
            "--manifest",
            str(manifest),
        ]
    ]
    if shutil.which("pwsh"):
        result.append(
            [
                "pwsh",
                "-NoProfile",
                "-File",
                str(source / "scripts/propagate-agentic-toolchain-maintenance.ps1"),
                "-Repo",
                str(target),
                "-Manifest",
                str(manifest),
            ]
        )
    return result


def run(command: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        command,
        cwd=ROOT,
        env=os.environ.copy(),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )


class ToolchainPropagationSecurityTests(unittest.TestCase):
    def test_variant_is_the_canonical_workflow_with_only_the_reviewed_sdk_overlay(self) -> None:
        canonical = (ROOT / WORKFLOW).read_text(encoding="utf-8")
        self.assertIn("fetch-depth: 0", canonical)
        name = "      - name: Install .NET 10 SDK\n"
        sdk = "          dotnet-version: 10.0.x\n"
        self.assertEqual(canonical.count(name), 1)
        self.assertEqual(canonical.count(sdk), 1)
        expected = canonical.replace(name, "      - name: Set up the pinned SDK and .NET 10 runtime\n")
        expected = expected.replace(sdk, "          global-json-file: global.json\n" + sdk)
        self.assertEqual((ROOT / CASETRACKER_VARIANT).read_text(encoding="utf-8"), expected)

    def test_variant_is_scoped_and_additional_changes_remain_drift(self) -> None:
        for shell in ("bash", "pwsh"):
            if not shutil.which(shell):
                continue
            with self.subTest(shell=shell), tempfile.TemporaryDirectory() as tmp:
                base = Path(tmp).resolve()
                source = prepare_source(base)
                for rel in (WORKFLOW, CASETRACKER_VARIANT):
                    dest = source / rel
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(ROOT / rel, dest)
                manifest = base / "manifest.json"
                legacy = b"# frozen project workflow fixture\n"
                manifest.write_text(json.dumps({"schemaVersion": 1,
                    "caseTrackerCSharpWorkflowPredecessorSha256": hashlib.sha256(legacy).hexdigest(),
                    "files": [{"path": WORKFLOW, "executable": False}]}), encoding="utf-8")
                for parent, custom in (("SecureCaseTrackerProjects", True),
                                       ("secure-case-tracker-projects", True), ("other", False)):
                    container = base / parent
                    container.mkdir()
                    target = prepare_target(container).rename(container / "SecureCaseTracker-CSharp")
                    subprocess.run(["git", "-C", str(target), "remote", "add", "origin",
                                    "https://github.com/hindermath/securecasetracker-csharp.git" if custom
                                    else "https://github.com/example/other.git"], check=True)
                    contract = target / EXECUTION_CONTRACT
                    contract.parent.mkdir(parents=True)
                    contract.write_text("retained project copy\n", encoding="utf-8")
                    command = next(c for c in commands(source, target, manifest) if c[0] == shell)
                    command += ["--home-dir" if shell == "bash" else "-HomeDir", str(base)]
                    check = "--check-only" if shell == "bash" else "-CheckOnly"
                    preview = "--dry-run" if shell == "bash" else "-DryRun"
                    result = run(command + [preview])
                    self.assertEqual(result.returncode, 0, result.stdout)
                    self.assertFalse((target / WORKFLOW).exists())
                    if custom:
                        (target / WORKFLOW).parent.mkdir(parents=True)
                        (target / WORKFLOW).write_bytes(legacy)
                        subprocess.run(["git", "-C", str(target), "add", "--", WORKFLOW], check=True)
                        subprocess.run(["git", "-C", str(target), "-c", "user.name=Fixture",
                                        "-c", "user.email=fixture@example.invalid", "commit", "-qm", "legacy"], check=True)
                    result = run(command)
                    self.assertEqual(result.returncode, 0, result.stdout)
                    expected = ROOT / (CASETRACKER_VARIANT if custom else WORKFLOW)
                    self.assertEqual((target / WORKFLOW).read_bytes(), expected.read_bytes())
                    self.assertEqual(contract.read_text(encoding="utf-8"), "retained project copy\n")
                    result = run(command + [check])
                    self.assertEqual(result.returncode, 0, result.stdout)
                    # Check a committed, project-specific deviation, not an
                    # untracked-file skip that could mask the comparison.
                    (target / WORKFLOW).write_bytes(expected.read_bytes() + b"# unexpected\n")
                    subprocess.run(["git", "-C", str(target), "add", "--", WORKFLOW], check=True)
                    subprocess.run(["git", "-C", str(target), "-c", "user.name=Fixture",
                                    "-c", "user.email=fixture@example.invalid", "commit", "-qm", "fixture"], check=True)
                    result = run(command + [check])
                    self.assertEqual(result.returncode, 1, result.stdout)
                    self.assertIn("[DRIFT]", result.stdout)
                    if custom:
                        result = run(command)
                        self.assertNotEqual(result.returncode, 0, result.stdout)
                        self.assertIn("unknown workflow revision", result.stdout)
                        self.assertTrue((target / WORKFLOW).read_bytes().endswith(b"# unexpected\n"))
                        subprocess.run(["git", "-C", str(target), "remote", "set-url", "origin",
                                        "https://github.com/example/wrong.git"], check=True)
                        result = run(command)
                        self.assertNotEqual(result.returncode, 0, result.stdout)
                        self.assertTrue((target / WORKFLOW).read_bytes().endswith(b"# unexpected\n"))

    def test_execution_contract_cannot_be_distributed_even_with_an_override(self) -> None:
        real = json.loads((SCRIPTS / "config/agentic-toolchain-maintenance-files.json").read_text())
        self.assertNotIn(EXECUTION_CONTRACT, {entry["path"] for entry in real["files"]})
        self.assertIn(CASETRACKER_VARIANT, real["referenceFiles"])
        self.assertNotIn(CASETRACKER_VARIANT, {entry["path"] for entry in real["files"]})
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            source = prepare_source(base)
            target = prepare_target(base)
            contract = source / EXECUTION_CONTRACT
            contract.parent.mkdir(parents=True)
            contract.write_text("not distributable\n", encoding="utf-8")
            manifest = base / "manifest.json"
            manifest.write_text(json.dumps({"schemaVersion": 1, "files": [
                {"path": EXECUTION_CONTRACT, "executable": False}]}), encoding="utf-8")
            for command in commands(source, target, manifest):
                result = run(command)
                self.assertNotEqual(result.returncode, 0, result.stdout)
                self.assertFalse((target / EXECUTION_CONTRACT).exists())

    def test_explicit_repository_with_linked_parent_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            source = prepare_source(base)
            outside = base / "outside"
            outside.mkdir()
            actual_target = prepare_target(outside)
            linked_parent = base / "linked"
            linked_parent.symlink_to(outside, target_is_directory=True)
            target = linked_parent / actual_target.name
            (source / "managed.txt").write_text("canonical\n", encoding="utf-8")
            manifest = base / "manifest.json"
            manifest.write_text(
                json.dumps(
                    {
                        "schemaVersion": 1,
                        "files": [{"path": "managed.txt", "executable": False}],
                    }
                ),
                encoding="utf-8",
            )
            for command in commands(source, target, manifest):
                with self.subTest(surface=command[0]):
                    result = run(command)
                    self.assertNotEqual(result.returncode, 0, result.stdout)
                    self.assertFalse((actual_target / "managed.txt").exists())

    def test_manifest_control_character_cannot_inject_second_path(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            source = prepare_source(base)
            target = prepare_target(base)
            (source / "safe.txt").write_text("safe\n", encoding="utf-8")
            outside = base / "outside.txt"
            outside.write_text("private\n", encoding="utf-8")
            manifest = base / "manifest.json"
            manifest.write_text(
                json.dumps(
                    {
                        "schemaVersion": 1,
                        "files": [
                            {"path": "safe.txt\n../outside.txt", "executable": False}
                        ],
                    }
                ),
                encoding="utf-8",
            )
            for command in commands(source, target, manifest):
                with self.subTest(surface=command[0]):
                    result = run(command)
                    self.assertNotEqual(result.returncode, 0, result.stdout)
                    self.assertEqual(outside.read_text(encoding="utf-8"), "private\n")
                    self.assertFalse((target / "safe.txt").exists())

    def test_linked_source_is_rejected_before_copy(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            source = prepare_source(base)
            target = prepare_target(base)
            outside = base / "outside.txt"
            outside.write_text("private\n", encoding="utf-8")
            (source / "managed.txt").symlink_to(outside)
            manifest = base / "manifest.json"
            manifest.write_text(
                json.dumps(
                    {
                        "schemaVersion": 1,
                        "files": [{"path": "managed.txt", "executable": False}],
                    }
                ),
                encoding="utf-8",
            )
            for command in commands(source, target, manifest):
                with self.subTest(surface=command[0]):
                    result = run(command)
                    self.assertNotEqual(result.returncode, 0, result.stdout)
                    self.assertFalse((target / "managed.txt").exists())

    def test_linked_target_parent_is_rejected_without_external_write(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            source = prepare_source(base)
            target = prepare_target(base)
            outside = base / "outside"
            outside.mkdir()
            (source / "managed").mkdir()
            (source / "managed/file.txt").write_text("canonical\n", encoding="utf-8")
            (target / "managed").symlink_to(outside, target_is_directory=True)
            manifest = base / "manifest.json"
            manifest.write_text(
                json.dumps(
                    {
                        "schemaVersion": 1,
                        "files": [
                            {"path": "managed/file.txt", "executable": False}
                        ],
                    }
                ),
                encoding="utf-8",
            )
            for command in commands(source, target, manifest):
                with self.subTest(surface=command[0]):
                    result = run(command)
                    self.assertNotEqual(result.returncode, 0, result.stdout)
                    self.assertFalse((outside / "file.txt").exists())

    def test_regular_managed_file_is_propagated(self) -> None:
        for surface in ("bash", "pwsh"):
            if surface == "pwsh" and not shutil.which("pwsh"):
                continue
            with self.subTest(surface=surface), tempfile.TemporaryDirectory() as tmp:
                base = Path(tmp)
                source = prepare_source(base)
                target = prepare_target(base)
                (source / "managed").mkdir()
                (source / "managed/file.txt").write_text("canonical\n", encoding="utf-8")
                manifest = base / "manifest.json"
                manifest.write_text(
                    json.dumps(
                        {
                            "schemaVersion": 1,
                            "files": [
                                {"path": "managed/file.txt", "executable": False}
                            ],
                        }
                    ),
                    encoding="utf-8",
                )
                command = next(item for item in commands(source, target, manifest) if item[0] == surface)
                result = run(command)
                self.assertEqual(result.returncode, 0, result.stdout)
                self.assertEqual(
                    (target / "managed/file.txt").read_text(encoding="utf-8"),
                    "canonical\n",
                )


if __name__ == "__main__":
    unittest.main()
