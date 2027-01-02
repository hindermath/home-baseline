"""Credential-free bundle import; authenticated host transport never opens target checkouts.

DE: Nur kanonische GitHub-Adressen; keine Ziel-Konfiguration auf dem Host.
EN: Only canonical GitHub addresses; no target configuration on the host.
"""
from __future__ import annotations

import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import tempfile
import time
import uuid
from contextlib import contextmanager


class BundleError(ValueError):
    pass


@contextmanager
def transport_workspace():
    """One private run directory; keep failed evidence, clean successful data."""
    workspace = Path(tempfile.mkdtemp(prefix="hb-host-bundles-")).resolve()
    os.chmod(workspace, 0o700)
    try:
        yield workspace
    except BundleError as exc:
        raise BundleError(f"Bundle transport blocked: {exc}; private diagnostic artifacts retained at {workspace}") from exc
    except Exception as exc:
        raise BundleError("Bundle transport blocked; private diagnostic artifacts retained at " + str(workspace)) from exc
    else:
        shutil.rmtree(workspace)


def canonical_url(target):
    # Derive the allowlist from the reviewed fleet, not from remote.get-url.
    url = target.get("remote", "")
    if not re.fullmatch(r"https://github\.com/hindermath/[A-Za-z0-9][A-Za-z0-9_.-]*\.git", url):
        raise BundleError("Transport requires a canonical hindermath HTTPS URL")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", target.get("id", "")):
        raise BundleError("Invalid target ID")
    branch = target.get("defaultBranch", "")
    if not valid_ref("refs/heads/" + branch):
        raise BundleError("Invalid default branch")
    return url


def valid_ref(ref):
    return (isinstance(ref, str) and ref.startswith("refs/heads/")
            and bool(re.fullmatch(r"refs/heads/[A-Za-z0-9_][A-Za-z0-9_./-]*", ref))
            and not any(s in ref for s in ("..", "//", "@{"))
            and not any(p.startswith(".") or p.endswith((".", ".lock")) for p in ref.split("/"))
            and not ref.endswith("/"))


def isolated_env():
    # Remove Git injection, tokens and agent credentials. The gh helper reads
    # the host's existing credential store; no secret enters an argv or bundle.
    env = {key: value for key, value in os.environ.items()
           if not key.startswith(("GIT_", "GH_", "GITHUB_", "SSH_"))
           and key not in ("LD_PRELOAD", "LD_LIBRARY_PATH", "DYLD_INSERT_LIBRARIES", "DYLD_LIBRARY_PATH")}
    env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_NO_REPLACE_OBJECTS="1",
               GIT_CONFIG_SYSTEM=os.devnull, GIT_TERMINAL_PROMPT="0", GIT_OPTIONAL_LOCKS="0")
    return env


def retryable_network_failure(stderr):
    detail = stderr.decode("utf-8", errors="replace") if isinstance(stderr, bytes) else (stderr or "")
    if re.search(r"authenticat|authoriz|permission|forbidden|not found|certificate|returned error: 40[134]", detail, re.I):
        return False
    return bool(re.search(
        r"timed?\s*out|timeout|connection (?:was )?(?:reset|closed|aborted|refused)|"
        r"could not resolve host|temporary failure in name resolution|failed to connect|"
        r"unexpected disconnect|early eof|recv failure|http/2 stream.*not closed cleanly|"
        r"(?:http(?:/\d(?:\.\d)?)?\s+|returned error:\s*)50[234]\b",
        detail, re.I,
    ))


def git_command(repository, arguments, *, network=False, input=None):
    git = shutil.which("git")
    if not git:
        raise BundleError("Git unavailable")
    command = [git, "-c", "core.fsmonitor=false", "-c", "core.hooksPath=" + os.devnull,
               "-c", "credential.helper=", "-c", "protocol.allow=never",
               "-c", "submodule.recurse=false", "-c", "fetch.recurseSubmodules=false",
               "-c", "gc.auto=0", "-c", "maintenance.auto=false"]
    if network:
        gh = shutil.which("gh")
        if not gh:
            raise BundleError("Host gh credential helper unavailable")
        # Fixed executable path, quoted for Git's helper shell; no user input.
        import shlex
        command += ["-c", "protocol.https.allow=always", "-c", "http.followRedirects=false",
                    "-c", "credential.helper=!" + shlex.quote(gh) + " auth git-credential"]
    if repository is not None:
        command += ["-c", "safe.directory=", "-c", "safe.directory=" + str(repository), "-C", str(repository)]
    # Git's transaction protocol is LF-delimited on Windows too. Text pipes
    # would translate LF to CRLF and corrupt commands/OIDs before update-ref.
    options = dict(input=input.encode("utf-8") if input is not None else None, text=False,
                   capture_output=True, env=isolated_env(), timeout=300,
                   cwd=str(repository) if repository is not None else tempfile.gettempdir())
    # Retry only host reads against the private bare staging repo, never imports.
    retry = network and arguments[0] in ("fetch", "ls-remote")
    for attempt in range(1, (3 if retry else 1) + 1):
        try:
            result = subprocess.run([*command, *arguments], **options)
        except subprocess.TimeoutExpired:
            if not retry:
                raise
            transient = True
        else:
            if not result.returncode:
                return result.stdout.decode("utf-8") if isinstance(result.stdout, bytes) else result.stdout
            transient = retry and retryable_network_failure(result.stderr)
        if not transient or attempt == 3:
            # Do not echo raw provider stderr, URLs, helper output or credentials.
            outcome = "temporary network failure" if transient else "command failed"
            raise BundleError(f"Isolated Git {arguments[0]}: {outcome} ({attempt} attempt(s))") from None
        time.sleep(2 ** (attempt - 1))


def parse_refs(text):
    refs = {}
    for line in text.splitlines():
        fields = line.split()
        if len(fields) != 2 or not re.fullmatch(r"[0-9a-f]{40}", fields[0]) or not valid_ref(fields[1]):
            raise BundleError("Unexpected bundle ref")
        if fields[1] in refs:
            raise BundleError("Duplicate bundle ref")
        refs[fields[1]] = fields[0]
    if not refs:
        raise BundleError("Empty branch snapshot")
    return refs


def validate_snapshot(snapshot, target, run_id):
    expected = {"schemaVersion", "runId", "targetId", "url", "defaultBranch", "refs", "createdAt", "bundleSha256"}
    if not isinstance(snapshot, dict) or set(snapshot) != expected or type(snapshot["schemaVersion"]) is not int or snapshot["schemaVersion"] != 1:
        raise BundleError("Invalid bundle snapshot")
    if (snapshot["runId"] != run_id or str(uuid.UUID(run_id)) != run_id
            or snapshot["targetId"] != target["id"] or snapshot["url"] != canonical_url(target)
            or snapshot["defaultBranch"] != target["defaultBranch"]):
        raise BundleError("Bundle target or run mismatch")
    refs = snapshot["refs"]
    if not isinstance(refs, dict) or parse_refs("\n".join(f"{oid} {ref}" for ref, oid in refs.items())) != refs:
        raise BundleError("Invalid snapshot refs")
    if "refs/heads/" + target["defaultBranch"] not in refs:
        raise BundleError("Default branch missing from snapshot")
    if not re.fullmatch(r"[0-9a-f]{64}", snapshot["bundleSha256"]):
        raise BundleError("Invalid bundle hash")
    try:
        stamp = datetime.datetime.fromisoformat(snapshot["createdAt"].replace("Z", "+00:00"))
        age = datetime.datetime.now(datetime.timezone.utc) - stamp
    except (ValueError, TypeError):
        raise BundleError("Invalid snapshot timestamp") from None
    if stamp.utcoffset() != datetime.timedelta(0) or not datetime.timedelta(minutes=-1) <= age <= datetime.timedelta(hours=1):
        raise BundleError("Snapshot is stale or from the future")


def download(target, run_id, workspace):
    """Host only: brand-new bare repo, explicit remote, never a target path."""
    url = canonical_url(target)
    try:
        return download_snapshot(target, run_id, Path(workspace), url)
    except BundleError as exc:
        raise BundleError(f"{target['id']}: {exc}") from exc


def download_snapshot(target, run_id, workspace, url):
    bare = workspace / "objects.git"
    if bare.exists() or bare.is_symlink():
        raise BundleError("Transport workspace is not fresh")
    git_command(None, ["init", "--bare", "--template=", str(bare)])
    git_command(bare, ["fetch", "--no-tags", "--no-recurse-submodules", url,
                       "+refs/heads/*:refs/heads/*"], network=True)
    refs = parse_refs(git_command(bare, ["for-each-ref", "--format=%(objectname) %(refname)", "refs/heads/"]))
    # Detect a moving remote before exporting the artifact; do not mix snapshots.
    lines = git_command(bare, ["ls-remote", "--symref", url, "HEAD", "refs/heads/*"], network=True).splitlines()
    head = [line for line in lines if line.endswith("\tHEAD")]
    current = parse_refs("\n".join(line for line in lines if not line.endswith("\tHEAD")))
    if refs != current:
        raise BundleError("Remote changed while downloading snapshot")
    expected_ref = "refs/heads/" + target["defaultBranch"]
    if len(head) != 2 or set(head) != {f"ref: {expected_ref}\tHEAD", f"{refs.get(expected_ref)}\tHEAD"}:
        raise BundleError("Remote default branch changed or is ambiguous")
    bundle = workspace / "snapshot.bundle"
    git_command(bare, ["bundle", "create", str(bundle), *sorted(refs)])
    os.chmod(bundle, 0o600)
    if bundle.stat().st_size > 1024 * 1024 * 1024:
        raise BundleError("Bundle exceeds 1 GiB limit")
    snapshot = {"schemaVersion": 1, "runId": run_id, "targetId": target["id"], "url": url,
                "defaultBranch": target["defaultBranch"], "refs": refs,
                "createdAt": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                "bundleSha256": hashlib.sha256(bundle.read_bytes()).hexdigest()}
    validate_snapshot(snapshot, target, run_id)
    return bundle, snapshot


def import_bundle(repository, bundle, snapshot, target, run_id, *, dry_run=False, prune=True):
    """Sandbox only: unbundle objects, then atomically update tracking refs only."""
    validate_snapshot(snapshot, target, run_id)
    repository, bundle = Path(repository), Path(bundle)
    if repository.resolve() != repository or not (repository / ".git").is_dir() or (repository / ".git").is_symlink():
        raise BundleError("Unsafe target Git directory")
    if git_command(repository, ["remote", "get-url", "origin"]).strip() != canonical_url(target):
        raise BundleError("Target origin does not match canonical remote")
    for name in ("objects", "objects/pack", "objects/info", "refs", "refs/remotes", "refs/remotes/origin"):
        path = repository / ".git" / name
        if path.resolve() != path:
            raise BundleError("Linked Git metadata directory is not allowed")
    refs = _check_bundle(repository, bundle, snapshot)
    if dry_run:
        return
    _unbundle(repository, bundle, refs)
    _track(repository, refs, prune=prune)


def _check_bundle(repository, bundle, snapshot):
    if bundle.resolve() != bundle or not bundle.is_file() or bundle.is_symlink():
        raise BundleError("Unsafe bundle file")
    if hashlib.sha256(bundle.read_bytes()).hexdigest() != snapshot["bundleSha256"]:
        raise BundleError("Bundle digest mismatch")
    with bundle.open("rb") as stream:
        if stream.readline() != b"# v2 git bundle\n":
            raise BundleError("Only complete version 2 bundles are accepted")
        for line in stream:
            if line == b"\n":
                break
            if line.startswith(b"-"):
                raise BundleError("Bundle prerequisites are not allowed")
    refs = parse_refs(git_command(repository, ["bundle", "list-heads", str(bundle)]))
    if refs != snapshot["refs"]:
        raise BundleError("Bundle refs do not match snapshot")
    git_command(repository, ["bundle", "verify", str(bundle)])
    return refs


def _unbundle(repository, bundle, refs):
    git_command(repository, ["bundle", "unbundle", str(bundle)])
    for oid in set(refs.values()):
        if git_command(repository, ["cat-file", "-t", oid]).strip() != "commit":
            raise BundleError("Branch head is not a commit")


def _tracking_refs(repository):
    old = {}
    for line in git_command(repository, ["for-each-ref", "--format=%(refname) %(objectname) %(symref)", "refs/remotes/origin/"]).splitlines():
        fields = line.split()
        if len(fields) == 2:
            old[fields[0]] = fields[1]
        elif fields[0] != "refs/remotes/origin/HEAD":
            raise BundleError("Unexpected symbolic tracking ref")
    return old


def _track(repository, refs, *, prune):
    old = _tracking_refs(repository)
    new = {ref.replace("refs/heads/", "refs/remotes/origin/", 1): oid for ref, oid in refs.items()}
    transaction = ["start"]
    for ref, oid in sorted(new.items()):
        transaction.append(f"update {ref} {oid} {old[ref]}" if ref in old else f"create {ref} {oid}")
    if prune:
        for ref in sorted(old.keys() - new.keys()):
            if ref != "refs/remotes/origin/HEAD":
                transaction.append(f"delete {ref} {old[ref]}")
    transaction += ["prepare", "commit"]
    git_command(repository, ["update-ref", "--no-deref", "--stdin"], input="\n".join(transaction) + "\n")


@contextmanager
def _received_file(stream):
    with tempfile.TemporaryDirectory(prefix="hb-bundle-") as directory:
        os.chmod(directory, 0o700)
        bundle = Path(directory).resolve() / "snapshot.bundle"
        total = 0
        with bundle.open("xb") as output:
            os.chmod(bundle, 0o600)
            while chunk := stream.read(1024 * 1024):
                total += len(chunk)
                if total > 1024 * 1024 * 1024:
                    raise BundleError("Bundle exceeds 1 GiB limit")
                output.write(chunk)
        yield bundle


def receive(payload, stream):
    """The input contains only a bounded snapshot and raw bundle, never credentials."""
    with _received_file(stream) as bundle:
        import_bundle(payload["repository"], bundle, payload["snapshot"], payload["target"],
                      payload["runId"], dry_run=payload["dryRun"])
    return {"status": "Verified" if payload["dryRun"] else "Imported"}


def _sync_paths(payload):
    """Match the target against the image's bound registry, including L1/L2 ownership."""
    target = payload["target"]
    registry = Path(payload["source"]) / "scripts/config/agentic-workspace-fleet.json"
    entries = [item for item in json.loads(registry.read_text(encoding="utf-8"))["targets"]
               if item.get("active") and item.get("kind") == "git-repository"]
    keys = ("id", "path", "remote", "defaultBranch")
    if not any(all(item[key] == target[key] for key in keys) for item in entries):
        raise BundleError("Target outside bound registry")
    root, repository = Path(payload["root"]), Path(payload["repository"])
    parts = target["path"].split("/")
    if (len(parts) not in (1, 2) or not root.is_dir() or root.resolve() != root
            or repository != root.joinpath(*parts[1:]) or repository.resolve() != repository):
        raise BundleError("Invalid sandbox target path")
    children = {item["path"].split("/")[1].casefold() for item in entries
                if item["path"].startswith(target["path"] + "/")}
    return repository, children


def _check_local_git(repository, branch, refs):
    git_dir = repository / ".git"
    if not git_dir.is_dir() or git_dir.resolve() != git_dir:
        raise BundleError("Expected standalone repository or empty directory")
    for name in ("commondir", "objects/info/alternates", "info/grafts", "shallow", "MERGE_HEAD",
                 "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-apply", "rebase-merge", "sequencer",
                 "BISECT_START", "index.lock"):
        if os.path.lexists(git_dir / name):
            raise BundleError("Unsafe metadata or operation in progress")
    written = ["HEAD", "refs/heads/" + branch,
               *(ref.replace("refs/heads/", "refs/remotes/origin/", 1) for ref in refs)]
    for name in ("index", "config", "config.worktree", "objects", "objects/pack", "objects/info",
                 "packed-refs", "ORIG_HEAD", "logs/ORIG_HEAD",
                 *written, *("logs/" + ref for ref in written)):
        if (git_dir / name).resolve() != git_dir / name:
            raise BundleError("Linked Git metadata")
    # Read config as data before the first worktree command. Refuse external
    # filters, config includes, overrides of the worktree and merge options.
    for name in ("config", "config.worktree"):
        config = git_dir / name
        if config.is_file():
            keys = git_command(None, ["config", "--file", str(config), "--no-includes",
                                      "--name-only", "--list"]).lower().splitlines()
            if any(key.startswith(("include.", "includeif.", "filter.", "merge.", "diff.", "url.",
                                   "core.worktree", "core.sparsecheckout", "remote.origin.promisor"))
                   or key.endswith(".mergeoptions") for key in keys):
                raise BundleError("Unsupported Git configuration")


def _sync_state(repository, target, refs):
    """A missing checkout is eligible only in a free path. Never repurpose a project."""
    if not repository.exists() or (repository.is_dir() and not any(repository.iterdir())):
        return None, None
    branch = target["defaultBranch"]
    _check_local_git(repository, branch, refs)
    if git_command(repository, ["remote", "get-url", "--all", "origin"]).strip() != canonical_url(target):
        raise BundleError("Unexpected origin")
    upstream = "refs/remotes/origin/" + branch
    local_ref = "refs/heads/" + branch
    if (git_command(repository, ["symbolic-ref", "--no-recurse", "HEAD"]).strip() != local_ref
            or git_command(repository, ["symbolic-ref", "HEAD"]).strip() != local_ref
            or git_command(repository, ["rev-parse", "--symbolic-full-name", "@{upstream}"]).strip() != upstream):
        raise BundleError("Unexpected branch or upstream")
    tracking = _tracking_refs(repository).get(upstream)
    if not tracking:
        raise BundleError("Missing origin tracking ref")
    if (git_command(repository, ["status", "--porcelain=v1", "--untracked-files=all"])
            or any(line[:2] != "H " for line in git_command(repository, ["ls-files", "-v"]).splitlines())):
        raise BundleError("Unclean or partially hidden worktree")
    return git_command(repository, ["rev-parse", "--verify", "HEAD"]).strip(), tracking


def _sync_apply(repository, bundle, payload, head, before):
    target = payload["target"]
    branch = target["defaultBranch"]
    if before is None:
        repository.mkdir(exist_ok=True)
        if any(repository.iterdir()):
            raise BundleError("Clone destination occupied")
        (repository / ".git").mkdir(mode=0o700)
        git_command(None, ["init", "--template=", "-b", branch, str(repository)])
        git_command(repository, ["remote", "add", "origin", canonical_url(target)])
    import_bundle(repository, bundle, payload["snapshot"], target, payload["runId"], prune=False)
    if before is None:
        # Populate the new checkout without forcing a reset.
        git_command(repository, ["read-tree", "-m", "-u", head])
        git_command(repository, ["update-ref", "refs/heads/" + branch, head, "0" * 40])
        git_command(repository, ["branch", "--set-upstream-to=origin/" + branch, branch])
        git_command(repository, ["remote", "set-head", "origin", branch])
    elif before != head:
        if _sync_state(repository, target, payload["snapshot"]["refs"]) != (before, head):
            raise BundleError("Repository changed during import")
        git_command(repository, ["merge", "--ff-only", "--no-autostash", "--no-stat",
                                 "--no-overwrite-ignore", head])
    if _sync_state(repository, target, payload["snapshot"]["refs"]) != (head, head):
        raise BundleError("Git synchronization postcondition failed")


def _check_incoming_paths(repository, bare, before, head):
    """Ignored files can obstruct an incoming path at any depth."""
    changes = git_command(bare, ["diff-tree", "-r", "--no-renames", "--diff-filter=AD",
                                 "--name-status", "-z", before, head]).split("\0")
    deleted = {name for status, name in zip(changes[::2], changes[1::2]) if status == "D"}
    for status, name in zip(changes[::2], changes[1::2]):
        if status != "A":
            continue
        path = repository
        for part in name.split("/"):
            path /= part
            try:
                mode = path.lstat().st_mode
            except FileNotFoundError:
                break
            if path != repository / name:
                if stat.S_ISDIR(mode):
                    continue
                # Git can replace a clean tracked file removed by the same
                # fast-forward with a directory. Never follow a symlink.
                if stat.S_ISREG(mode) and path.relative_to(repository).as_posix() in deleted:
                    break
            raise BundleError("Incoming file overlaps existing or linked path")


def receive_git_sync(payload, stream):
    """GitSyncOnly worker. The caller verifies the entire fleet before applying any target."""
    stage = payload.get("stage")
    if stage not in ("verify", "apply") or payload.get("dryRun") is not (stage == "verify"):
        raise BundleError("Invalid synchronization stage")
    target, snapshot = payload["target"], payload["snapshot"]
    validate_snapshot(snapshot, target, payload["runId"])
    repository, children = _sync_paths(payload)
    head = snapshot["refs"]["refs/heads/" + target["defaultBranch"]]
    with _received_file(stream) as bundle:
        # The complete graph lives only in disposable storage during verification.
        bare = bundle.parent / "check.git"
        git_command(None, ["init", "--bare", "--template=", str(bare)])
        refs = _check_bundle(bare, bundle, snapshot)
        if "refs/heads/HEAD" in refs:
            raise BundleError("Reserved origin/HEAD")
        _unbundle(bare, bundle, refs)
        before, tracking = _sync_state(repository, target, refs)
        if before is not None and before != head:
            git_command(bare, ["merge-base", "--is-ancestor", before, head])
            _check_incoming_paths(repository, bare, before, head)
        if children:
            for oid in {before, head} - {None}:
                paths = git_command(bare, ["ls-tree", "-z", "--name-only", oid]).split("\0")
                if children.intersection(name.casefold() for name in paths):
                    raise BundleError("Parent checkout conflicts with a nested repository")
        if stage == "apply":
            if "expectedBefore" not in payload or before != payload["expectedBefore"]:
                raise BundleError("Repository changed since verification")
            if _sync_paths(payload)[0] != repository or _sync_state(repository, target, refs) != (before, tracking):
                raise BundleError("Repository changed before import")
            _sync_apply(repository, bundle, payload, head, before)
            tracking = head
    return {"status": "Verified" if stage == "verify" else "Synced",
            "before": before, "head": head, "tracking": tracking}
