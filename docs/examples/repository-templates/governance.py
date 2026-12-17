"""Lokale Initialisierung / Local initialization from a trusted Level 0 checkout."""
import io
import json
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import zipfile

from create import BASE, PROFILE


def initialize(target):
    def config(path):
        return json.loads((BASE / "scripts/config" / path).read_text(encoding="utf-8"))

    matrix = "spec-kit-governance-presets.json"
    if config("spec-kit-preset-profiles.json")["profiles"][PROFILE]["presetConfig"] != "scripts/config/" + matrix:
        raise ValueError(PROFILE)
    presets = config(matrix)["presets"]
    paths = ["docs/secure-development", ".specify/templates"]
    with TemporaryDirectory() as temp:
        data = subprocess.check_output(["git", "archive", "--format=zip", "HEAD", *paths,
                                        ".specify/presets"], cwd=BASE)
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            archive.extractall(temp)
        for path in paths:
            shutil.copytree(Path(temp, path), target / path)
        for item in presets:
            folder = Path(temp, ".specify/presets", item["id"])
            shutil.rmtree(folder / ".composed", ignore_errors=True)
            subprocess.run(["specify", "preset", "add", "--dev", str(folder),
                            "--priority", str(item["priority"])], cwd=target, check=True)
    registry = json.loads((target / ".specify/presets/.registry").read_text(encoding="utf-8"))["presets"]
    if set(registry) != {p["id"] for p in presets}:
        raise ValueError(PROFILE)
    for p in presets:
        installed = registry[p["id"]]
        if (installed["version"].lstrip("v") != p["version"].lstrip("v")
                or installed["priority"] != p["priority"] or not installed["enabled"]):
            raise ValueError(p["id"])
    subprocess.run(["specify", "preset", "resolve", "dependency-audit-template"], cwd=target, check=True)
