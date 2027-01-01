"""Install verified preset ZIPs offline in an isolated candidate before publication.

DE: Nur der geprüfte Kandidat erreicht das Projekt. Keine Downloads oder Git-Änderungen.
EN: Only the validated candidate reaches the project. No downloads or Git writes.
"""
from __future__ import annotations

import argparse
import contextlib
import hashlib
import io
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[2]
MATRIX = ROOT / "scripts/config/spec-kit-constitution-governance-presets.json"
LOCK = ROOT / "docs/maintenance/preset-source-lock.json"
PRESETS = ".specify/presets"
REGISTRY = PRESETS + "/.registry"
AGENTS = (".agents/skills", ".claude/skills", ".claude/commands", ".github/agents",
          ".github/prompts", ".opencode/command", ".opencode/commands", ".gemini/commands", ".codex/skills")
INPUTS = (".specify/templates", ".specify/integrations", ".specify/extensions",
          ".specify/init-options.json", ".specify/integration.json")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def identity(manifest, name, version):
    for key, value in (("id", name), ("version", version.removeprefix("v"))):
        found = re.findall(r"""(?m)^  """ + key + r""": ['"]?([^'"\s]+)['"]? *$""", manifest)
        require(found == [value], "Preset manifest drift: " + name)


def unpack(data, destination, item, commit):
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        require(archive.comment == commit.encode("ascii"), "Archive commit mismatch")
        members = archive.infolist()
        require(0 < len(members) <= 4096 and sum(m.file_size for m in members) <= 64 << 20,
                "Invalid package size")
        roots = set()
        for member in members:
            parts = member.filename.removesuffix("/").split("/")
            kind = stat.S_IFMT(member.external_attr >> 16)
            require(kind in (0, stat.S_IFREG, stat.S_IFDIR) and
                    all(p not in ("", ".", "..") and not p.endswith((" ", "."))
                        and not re.search(r"[\\:\x00-\x1f]", p) and p.lower() != ".git"
                        for p in parts), "Unsafe preset archive member")
            roots.add(parts[0])
            target = destination.joinpath(*parts[1:])
            if member.is_dir():
                target.mkdir(parents=True, exist_ok=True)
            else:
                require(len(parts) > 1, "Missing package root")
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open("xb") as output:
                    output.write(archive.read(member))
                if os.name != "nt" and (member.external_attr >> 16) & 0o111:
                    target.chmod(0o755)
        require(len(roots) == 1, "Multiple archive roots")
    identity((destination / "preset.yml").read_text(encoding="utf-8"), item["id"], item["version"])


def prepare(matrix, lock, cache, packages):
    """Check all pins and exact bytes before launching even the first installer."""
    by_id = {entry["id"]: entry for entry in lock}
    require(matrix and len(by_id) == len(lock), "Empty matrix or ambiguous source lock")
    require(cache.is_dir() and cache.absolute() == cache.resolve(), "Unsafe archive directory")
    result, priorities = {}, set()
    for item in matrix:
        name, priority = item["id"], item["priority"]
        require(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) and name not in result,
                "Invalid or duplicate preset")
        require(type(priority) is int and priority > 0 and priority not in priorities, "Invalid priority")
        priorities.add(priority)
        pin = by_id[name]
        url = "https://github.com/hindermath/spec-kit-preset-" + name
        require(pin["tag"] == item["version"] and re.fullmatch(r"v\d+\.\d+\.\d+", pin["tag"])
                and pin["repository"] == item["repository"] == url
                and pin["archiveUrl"] == item["archiveUrl"] == url + "/archive/refs/tags/" + pin["tag"] + ".zip"
                and re.fullmatch("[0-9a-f]{40}", pin["commit"]), "Source mismatch: " + name)
        file = cache / (name + ".zip")
        require(file.is_file() and not file.is_symlink() and file.stat().st_size <= 16 << 20,
                "Missing or unsafe archive: " + name)
        data = file.read_bytes()
        require(hashlib.sha256(data).hexdigest() == pin["archiveSha256"], "Archive SHA-256: " + name)
        unpack(data, packages / name, item, pin["commit"])
        result[name] = packages / name
    return result


def checked(repo, name):
    path = repo / name
    require(path.resolve() == path and path.is_relative_to(repo), "Unsafe project path: " + name)
    return path


def snapshot(repo):
    files = {}
    for name in (PRESETS, *AGENTS, *INPUTS):
        root = checked(repo, name)
        if not root.exists():
            continue
        for path in ([root] if root.is_file() else root.rglob("*")):
            if ".cache" in path.relative_to(repo).parts:
                continue
            require(not path.is_symlink(), "Project link in " + name)
            if path.is_dir():
                continue
            require(path.is_file() and path.resolve() == path, "Unsafe project entry")
            files[path.relative_to(repo).as_posix()] = (path.read_bytes(), stat.S_IMODE(path.stat().st_mode))
    return files


def store(path, content):
    if content is None:
        path.unlink()
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    data, mode = content
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
        tmp = Path(handle.name)
        try:
            handle.write(data)
            handle.close()
            tmp.chmod(mode)
            os.replace(tmp, path)
        finally:
            tmp.unlink(missing_ok=True)


def normalized(path):
    # Check every supplied component before collapsing "..".
    original = path.expanduser().absolute()
    for component in (*reversed(original.parents), original):
        require(not component.is_symlink(), "Symlink in input path")
    return Path(os.path.abspath(original))


def revision(repo):
    def git(*args):
        return subprocess.check_output(["git", "-C", str(repo), *args],
                                       text=True, timeout=20).strip()
    head = git("rev-parse", "--verify", "HEAD")
    branch = git("symbolic-ref", "--quiet", "HEAD")
    if os.environ.get("HB_OFFLINE_HEAD"):
        require(head == os.environ["HB_OFFLINE_HEAD"] == git("rev-parse", "origin/HEAD")
                and branch == os.environ.get("HB_OFFLINE_BRANCH"), "Delegated revision changed")
    return head, branch


@contextlib.contextmanager
def checkout_lock(repo, start):
    lock = checked(repo, ".git/index.lock")
    with lock.open("xb") as handle:
        identity = os.fstat(handle.fileno())
    try:
        require(revision(repo) == start, "Checkout changed before repair")
        require_clean(repo)
        yield
    finally:
        if lock.exists() and os.path.samestat(identity, lock.lstat()):
            lock.unlink()


def move_expected(path, saved, expected):
    # Claim the actual entry, then check it. A race never discards the displaced bytes.
    saved.parent.mkdir(parents=True, exist_ok=True)
    path.rename(saved)
    if saved.is_symlink() or read_file(saved) != expected:
        if not saved.is_symlink() and saved.is_file():
            os.link(saved, path)
        raise RuntimeError("Concurrent edit preserved for review")


def publish(repo, before, after, verify):
    delta = sorted(k for k in before.keys() | after.keys() if before.get(k) != after.get(k))
    # Refuse file/directory changes before creating any backup or publishing any entry.
    for name in delta:
        path = checked(repo, name)
        require(not path.is_dir() and not any(p.is_file() for p in path.parents),
                "File/directory transition requires review")
    marker = checked(repo, ".specify/.preset-repair")
    marker.mkdir(mode=0o700)
    changed, made = [], set()
    try:
        if snapshot(repo) != before:
            raise RuntimeError("Project changed during preview")
        (marker / "changes.json").write_text(json.dumps(delta), encoding="utf-8")
        for name in delta:
            if name in after:
                store(marker / "new" / name, after[name])
        for name in delta:
            path = checked(repo, name)
            for parent in path.parents:
                if parent.exists():
                    break
                made.add(parent)
            if name in before:
                move_expected(path, marker / "old" / name, before[name])
            changed.append(name)
            if name in after:
                path.parent.mkdir(parents=True, exist_ok=True)
                os.link(marker / "new" / name, path)
        verify()
        if snapshot(repo) != after:
            raise RuntimeError("Post-install snapshot differs")
        for name in changed:
            if name in before and read_file(marker / "old" / name) != before[name]:
                raise RuntimeError("Concurrent edit to original")
    except Exception:
        for name in reversed(changed):
            path = checked(repo, name)
            if name in after and path.exists():
                staged = marker / "new" / name
                if not path.samefile(staged):
                    raise RuntimeError("Concurrent edit, retain .specify/.preset-repair for review")
                move_expected(path, marker / "rollback" / name, after[name])
            if name in before:
                os.link(marker / "old" / name, path)
        for folder in sorted(made, key=lambda p: len(p.parts), reverse=True):
            if folder.exists() and not any(folder.iterdir()):
                folder.rmdir()
        # With asynchronous interruption or a displaced conflict, retain the evidence.
        if snapshot(repo) == before or not (marker / "changes.json").exists():
            shutil.rmtree(marker)
        raise
    shutil.rmtree(marker)


def read_file(path):
    if not path.exists():
        return None
    require(path.is_file(), "Expected a regular file")
    return path.read_bytes(), stat.S_IMODE(path.stat().st_mode)


def validate(repo, matrix):
    installed = json.loads((repo / REGISTRY).read_bytes())["presets"]
    require(set(installed) == {i["id"] for i in matrix}, "Unexpected installed preset set")
    for item in matrix:
        name = item["id"]
        record = installed[name]
        require(record["enabled"] is True and record["priority"] == item["priority"]
                and record["version"] == item["version"].removeprefix("v"), "Registry mismatch: " + name)
        identity((repo / PRESETS / name / "preset.yml").read_text(encoding="utf-8"), name, item["version"])


def compose_skills(candidate, registry):
    # Spec Kit can emit the last wrapper alone for Claude. Use the resolved template.
    options = candidate / ".specify/init-options.json"
    shell = json.loads(options.read_bytes()).get("script", "sh") if options.exists() else "sh"
    require(shell in ("sh", "ps"), "Unknown script type")
    version = registry["security-governance"]["version"]
    for cmd in ("plan", "specify", "tasks"):
        name = "speckit." + cmd
        skill = candidate / (".claude/skills/speckit-" + cmd + "/SKILL.md")
        if skill.exists():
            source = candidate / PRESETS / "security-governance/.composed" / (name + ".md")
            _, header, body = source.read_text(encoding="utf-8").split("---\n", 2)
            description = re.search(r"(?m)^description: .+(?:\n  .+)*", header)
            require(description, "Missing description")
            if "{SCRIPT}" in body:
                script = re.search(r"(?m)^  " + shell + r": (scripts/.+)$", header)
                require(script, "Missing setup script")
                body = body.replace("{SCRIPT}", ".specify/" + script[1])
            body = re.sub(r"__SPECKIT_COMMAND_([A-Z]+)__", lambda m: "/speckit-" + m[1].lower(),
                          body.replace("{ARGS}", "$ARGUMENTS"))
            body = re.sub(r"(?<!\.specify)/memory/constitution.md", ".specify/memory/constitution.md", body)
            text = (f"---\nname: speckit-{cmd}\n{description[0]}\n"
                    "compatibility: Requires spec-kit project structure with .specify/ directory\n"
                    f"metadata:\n  author: github-spec-kit\n  source: security-governance v{version}:{name}.md\n"
                    f"---\n\n{body.strip()}\n")
            skill.write_bytes(text.encode())
        for root, leaf in ((".claude/skills", f"speckit-{cmd}/SKILL.md"),
                           (".agents/skills", f"speckit-{cmd}/SKILL.md"),
                           (".github/agents", name + ".agent.md"),
                           (".opencode/command", name + ".md"), (".opencode/commands", name + ".md")):
            path = candidate / root / leaf
            if path.exists():
                body = path.read_text(encoding="utf-8")
                wrappers = ("Security", "Architecture", "iSAQB Architecture", "A11Y", "Cross-Platform", "Agent Parity")
                require("{CORE_TEMPLATE}" not in body and all(
                    f"apply the {wrapper} Governance preset:" in body for wrapper in wrappers),
                    "Incomplete composition: " + name)


def verify_modes(candidate, packages):
    if os.name == "nt":
        return
    for name, folder in packages.items():
        for source in folder.rglob("*"):
            if not source.is_file():
                continue
            target = checked(candidate, PRESETS + "/" + name + "/" + source.relative_to(folder).as_posix())
            if target.is_file():
                require((source.stat().st_mode & 0o111) == (target.stat().st_mode & 0o111),
                        "Changed executable bits: " + name)
            else:
                require(not (source.stat().st_mode & 0o111), "Missing executable: " + name)


def verify_surfaces(old, records):
    for name, previous in old.items():
        for field in ("registered_commands", "registered_skills"):
            prior = previous.get(field, {})
            current = records[name].get(field, {})
            if not prior:
                continue
            if isinstance(prior, dict):
                require(isinstance(current, dict) and all(
                    isinstance(commands, list) and isinstance(current.get(agent), list)
                    and set(commands) <= set(current[agent]) for agent, commands in prior.items()),
                    "Agent registration loss requires review: " + name)
            else:
                require(isinstance(prior, list) and isinstance(current, list)
                        and set(prior) <= set(current), "Skill registration loss requires review: " + name)


def finalize(candidate, before, old):
    registry = json.loads((candidate / REGISTRY).read_bytes())
    records = registry["presets"]
    compose_skills(candidate, records)
    require(old.keys() <= records.keys(), "Missing replacement")
    verify_surfaces(old, records)
    for name in old.keys() & records.keys():
        if "installed_at" in old[name] and dict(records[name], installed_at=old[name]["installed_at"]) == old[name]:
            records[name] = old[name]
    registry["presets"] = {name: records[name] for name in [*old, *records]}
    (candidate / REGISTRY).write_bytes(json.dumps(registry, indent=2, ensure_ascii=False).encode())
    after = snapshot(candidate)
    for name in before.keys() | after.keys():
        if before.get(name) != after.get(name) and not name.startswith(PRESETS + "/"):
            require(any(name.startswith(root + "/speckit") for root in AGENTS),
                    "Unexpected generated file: " + name)
            if name in after and name.endswith(".md"):
                data, mode = after[name]
                if name in before and before[name][0].rstrip() == data.rstrip():
                    after[name] = before[name]
                else:
                    after[name] = (data.rstrip() + b"\n", mode)
    return after


def require_clean(repo):
    status = subprocess.run(["git", "--no-optional-locks", "-C", str(repo), "status",
                             "--porcelain=v1", "--untracked-files=all"], check=True,
                            capture_output=True, timeout=30)
    require(not status.stdout, "Dirty worktree requires review")


def repair(repo, config, cache, preview):
    require(config.resolve() == MATRIX and MATRIX.is_file(), "Offline repair requires the canonical 15-preset matrix")
    require(repo.resolve() == repo and (repo / ".specify").is_dir() and (repo / ".git").exists(),
            "Invalid repository root")
    require(not checked(repo, ".specify/.preset-repair").exists(), "Interrupted repair requires review")
    matrix = json.loads(MATRIX.read_bytes())["presets"]
    require(len(matrix) == 15, "Unexpected profile")
    start = revision(repo)
    require_clean(repo)
    before = snapshot(repo)
    with tempfile.TemporaryDirectory(prefix="offline-preset-") as directory:
        temp = Path(directory).resolve()
        packages = prepare(matrix, json.loads(LOCK.read_bytes())["presets"], cache, temp / "packages")
        old = json.loads(before[REGISTRY][0])["presets"] if REGISTRY in before else {}
        require(set(old) <= set(packages), "Unexpected presets require review")
        candidate = temp / "candidate"
        (candidate / PRESETS).mkdir(parents=True)
        for name in AGENTS:
            if (repo / name).is_dir():
                (candidate / name).mkdir(parents=True)
        for name, value in before.items():
            if name.startswith(PRESETS + "/"):
                require(name == REGISTRY or name.split("/")[2] in packages, "Unexpected preset data")
                continue
            store(candidate / name, value)
        # Rebuild from trusted packages. Do not execute remove against project registry data.
        env = {k: v for k, v in os.environ.items() if not k.startswith(("SPECIFY_", "PYTHON"))}
        env.update(HOME=str(temp), XDG_CACHE_HOME=str(temp / "cache"), PYTHONIOENCODING="utf-8",
                   PYTHONNOUSERSITE="1", PYTHONDONTWRITEBYTECODE="1")
        for item in matrix:
            name = item["id"]
            print("replace" if name in old else "add", name, item["version"], item["priority"])
            if not preview:
                subprocess.run(["specify", "preset", "add", "--dev", str(packages[name]),
                                "--priority", str(item["priority"])], cwd=candidate, env=env,
                               check=True, timeout=60, stdin=subprocess.DEVNULL)
        if preview:
            return
        for path in (candidate / PRESETS).rglob("*.md"):
            data = path.read_bytes()
            normalized = re.sub(rb"[ \t]+(?=\r?$)", b"", data, flags=re.MULTILINE)
            if data != normalized:
                path.write_bytes(normalized)
        validate(candidate, matrix)
        verify_modes(candidate, packages)
        after = finalize(candidate, before, old)
        def verify():
            validate(repo, matrix)
            require(revision(repo) == start, "Checkout changed during repair")
        with checkout_lock(repo, start):
            publish(repo, before, after, verify)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verified offline preset replacement")
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--offline-dir", type=Path, required=True)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    repair(normalized(args.repo), args.config, normalized(args.offline_dir), args.dry_run)
