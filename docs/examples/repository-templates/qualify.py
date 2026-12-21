"""Prüfung in Wegwerfkopien / Test fresh temporary copies."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import shutil
import sys
from tempfile import TemporaryDirectory

from create import AGENTS, BASE, HERE, PROFILE, SOURCES, STARTERS, LESSONS, create, fingerprint, payload, validate

EXPECTED = {
    **{kind: spec["digest"] for kind, spec in STARTERS.items()},
    "compiler": "125891e7bc52671baba36d86b0f8807e125dc44941cc314df2e07980ce00e516",
    "calculator": "8b065298ab0102800cd9e5947fefc0b5c3eba33dc72e2019871c6071ec9bf642",
    "inventory": "5c7da742c0635da181b91c2301c25e55fb2f4bdf7aad74a5c1b3d99cbc51e145",
    "terminal": "778f98ed8d907eb292935f198d63a3a24757e248ebb412e6a0b7dea449df5217"
}


def require(ok, label):
    if not ok:
        raise RuntimeError(label)


def verify(files, kind):
    require(fingerprint(files) == EXPECTED[kind], "payload drift")
    require(len({files[path] for path in AGENTS}) == 1, "agent parity")
    require(not re.search(r"TinyPl0|TinyCalc|MicroCalc|Pl0\.|SECRET_TEST|/Users/", str(files), re.I), "identity")
    pins = re.findall(r"uses:\s+(.+)", files[".github/workflows/test.yml"])
    require(len(pins) == (1 if kind in ("command", "sandbox") else 2) and all(re.fullmatch(r"actions/[\w-]+@[0-9a-f]{40}", x) for x in pins), "pins")


def rejects(error, fn, *args):
    try:
        fn(*args)
    except error:
        return
    raise RuntimeError(f"Expected failure / Fehler erwartet: {fn.__name__}")


def run(root, *args, status=0):
    p = subprocess.run(args, cwd=root, capture_output=True, encoding="utf-8", errors="replace")
    require(p.returncode == status, (args, p.returncode, p.stdout, p.stderr))
    return p.stdout.strip(), p.stderr.strip()


def governance(root):
    from governance import initialize
    run(root, "git", "init", "-q", "-b", "main")
    initialize(root)
    require(not run(root, "git", "remote")[0], "remote")
    require("security-governance" in run(root, "specify", "preset", "resolve", "dependency-audit-template")[0],
            "dependency-audit-template")
    gsdb = ["bash", BASE / "scripts/check-gsdb-self-assessment.sh", "--repo", root,
            "--preset-profile", PROFILE, "--check-only", "--fail-on-open"]
    if (root / "gsdb.json").is_file():
        gsdb.extend(["--registry", root / "gsdb.json", "--home-dir", root])
    run(root, *gsdb)
    registry = root / ".specify/presets/.registry"
    registry.rename(root / "registry.backup")
    try:
        run(root, *gsdb, status=1)
    finally:
        (root / "registry.backup").rename(registry)
    run(root, *gsdb)
    if shutil.which("gitleaks"):
        run(root, "gitleaks", "dir", "--redact", "--no-banner", ".")
    run(root, "git", "add", ".")
    commit = ["git", "-c", "user.name=Template Test", "-c", "user.email=test@example.invalid",
              "commit", "--no-gpg-sign", "-qm"]
    run(root, *commit, "Initialize test instance")
    stats = ["bash", BASE / "scripts/render-project-statistics.sh", "--repo", root, "--json"]
    run(root, *stats, "--dry-run")
    run(root, *stats)
    run(root, "git", "add", "docs/project-statistics.md")
    run(root, *commit, "Render statistics")
    require(json.loads(run(root, *stats, "--check-only")[0])["status"] == "CURRENT", "ledger")
    require(not run(root, "git", "status", "--porcelain")[0], "dirty")
    print(root.name, "GSDB OK, statistics CURRENT", run(root, "git", "rev-parse", "HEAD")[0], flush=True)


def qualify(kind, full, exchange):
    c = json.loads((HERE / (kind + ".json")).read_text(encoding="utf-8"))
    require(c["kind"] == kind, "kind")
    for key in c:
        rejects(ValueError, validate, {k: v for k, v in c.items() if k != key})
        rejects(ValueError, validate, dict(c, **{key: "../escape"}))
    for key, value in [("owner", "bad--owner"), ("remote", "https://github.com/x/y"),
                       ("visibility", "public"), ("name", "CON"), ("package", "TinyCalc")]:
        rejects(ValueError, validate, dict(c, **{key: value}))
    files = payload(c)
    verify(files, kind)
    for missing in ("LICENSE", ".github/dependabot.yml", ".github/workflows/test.yml", "AGENTS.md"):
        rejects(RuntimeError, verify, {k: v for k, v in files.items() if k != missing}, kind)
    for key, value in [("extra", "x"), ("Module.cs", "SECRET_TEST"), ("Program.cs", "Pl0.Core")]:
        rejects(RuntimeError, verify, dict(files, **{key: value}), kind)
    renamed = dict(c, name="LabNext", namespace="Learning.LabNext", package="Learning.LabNext.Core",
                   owner="school-team", remote="https://github.com/school-team/LabNext")
    renamed_files = payload(renamed)
    require(c["name"] not in str(renamed_files) and "Learning.LabNext" in renamed_files["constitution.md"],
            "stale name")
    for index in range(1, 6):
        lesson = f"learning/{LESSONS[kind]}-{index:02}/README.md"
        require(lesson in files and len(files[lesson].strip()) > 100, lesson)
        rejects(RuntimeError, verify, {k: v for k, v in files.items() if k != lesson}, kind)
    for attempt in range(2):
        with TemporaryDirectory() as temp:
            root = Path(temp, c["name"])
            create(c, root)
            rejects(FileExistsError, create, c, root)
            actual = {f.relative_to(root).as_posix(): f.read_bytes().decode() for f in root.rglob("*") if f.is_file()}
            verify(actual, kind)
            if full and attempt == 0:
                governance(root)
            if kind in STARTERS:
                run(root, *STARTERS[kind]["test"].split())
                print(kind, attempt + 1, fingerprint(actual), flush=True)
                continue
            require(run(root, "dotnet", "--version")[0] == "11.0.101", "SDK")
            if kind not in SOURCES:
                run(root, "dotnet", "build", "--disable-build-servers", "App.csproj")
                run(root, sys.executable, "tests/check.py")
                app = ["dotnet", root / "bin/Debug/net11.0" / (c["name"] + ".dll")]
                report = exchange / f"report-{attempt}.json"
                empty = exchange / f"empty-{attempt}.json"
                if kind == "inventory":
                    run(root, *app, "examples/devices.json", report)
                    sample_data = json.loads(files["examples/devices.json"])
                    sample_data["devices"] = sample_data["devices"][:1]
                    (root / "one.json").write_text(json.dumps(sample_data), encoding="utf-8")
                    run(root, *app, "one.json", empty)
                else:
                    require(json.loads(report.read_bytes()) == json.loads(files["examples/report.json"]),
                            "export differs from sample")
                    out, err = run(root, *app, "--text", report)
                    require(not err and all(k in out for k in ("INV-104", "SN-1001", "SN-1002")), "import")
                    out, err = run(root, *app, "--text", empty)
                    require(not err and "Matches: 0" in out and "INV-104" not in out, "empty import")
                print(kind, attempt + 1, fingerprint(actual), flush=True)
                continue
            run(root, "dotnet", "run", "--disable-build-servers", "--project", "App.csproj",
                "-c", "Release", "--", "--test")
            app = ["dotnet", root / "bin/Release/net11.0" / (c["name"] + ".dll")]
            _, _, sample, expected, _ = SOURCES[kind]
            require(run(root, *app, sample) == (expected, ""), "output")
            for bad in ([], ["?"], ["x" * 65], ["1", "2"]):
                out, err = run(root, *app, *bad, status=2)
                require(not out and "Gib " in err and " / Enter " in err and "\x1b" not in err, "text")
            print(kind, attempt + 1, fingerprint(actual), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="Spec Kit, GSDB, Git, statistics (macOS/Linux)")
    options = parser.parse_args()
    with TemporaryDirectory() as exchange:
        for pilot in LESSONS:
            qualify(pilot, options.full, Path(exchange))
