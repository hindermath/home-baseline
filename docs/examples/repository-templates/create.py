"""Lokale Startprojekte / Local starter projects. Python 3.11+."""
import argparse
import hashlib
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
PROFILE = "standard-eight-governance-presets"
SOURCES = {
    "compiler": ("TokenKind", "Pl0.Core", "2+3", "5",
                 "313011769b1f6517d9ddd0d144a4222a9158850f33a5a71990357e61660b70bb"),
    "calculator": ("EvaluationResult", "MicroCalc.Core.Formula", "=A1+3", "13",
                   "b0c3d690cc06f447521831acb5bed93779fd7e8294f9e0bdfae2dd66a834d329"),
}
LESSONS = {"compiler": "SL", "calculator": "SH", "inventory": "IL", "terminal": "TL"}
STARTERS = json.loads((HERE / "starters.json").read_text(encoding="utf-8"))
LESSONS.update({kind: spec["prefix"] for kind, spec in STARTERS.items()})
AGENTS = ("AGENTS.md", "CLAUDE.md", "GEMINI.md", ".github/copilot-instructions.md",
          ".github/agents/copilot-instructions.md")


def validate(c):
    keys = "kind name namespace package owner remote visibility platform profile".split()
    if not isinstance(c, dict) or set(c) != set(keys) or any(type(c[k]) is not str for k in keys):
        raise ValueError("Parameter / parameters")
    name, owner = c["name"], c["owner"]
    if (c["kind"] not in LESSONS or c["platform"] != STARTERS.get(c["kind"], {}).get("platform", "net11.0")
            or c["profile"] != PROFILE or c["visibility"] != "private"
            or not re.fullmatch(r"[A-Z][A-Za-z0-9]{2,31}", name)
            or not re.fullmatch(r"[A-Z][A-Za-z0-9]{1,30}(\.[A-Z][A-Za-z0-9]{1,30}){1,2}", c["namespace"])
            or c["namespace"].split(".")[-1] != name
            or c["package"] != c["namespace"] + ".Core"
            or not re.fullmatch(r"[A-Za-z0-9](?:-?[A-Za-z0-9]){0,38}", owner)
            or c["remote"] != f"https://github.com/{owner}/{name}"
            or re.search(r"tinypl0|tinycalc|microcalc|pl0|secret_test", json.dumps(c), re.I)
            or name.upper() in {"CON", "PRN", "AUX", "NUL", "PROGRAM", "SYSTEM", "TOKENKIND",
                                "EVALUATIONRESULT"} or re.fullmatch(r"(?i)(COM|LPT)[1-9]", name)):
        raise ValueError("Ungültige Konfiguration / invalid configuration")


def read(file, expected=None):
    text = (HERE / file).read_text(encoding="utf-8")
    if expected and hashlib.sha256(text.encode()).hexdigest() != expected:
        raise ValueError(file)
    return text


def starter(files, c):
    kind, name = c["kind"], c["name"]
    spec = STARTERS[kind]
    files[".gitattributes"] = "* text=auto eol=lf\n"
    security = read("security-labs.md")
    files["docs/security/README.md"] = security
    files["constitution.md"] = f"# {name}\n\n{c['platform']} · {c['namespace']}\n\n" + security
    registry = {"sandbox": "go", "handoff": "dotnet"}.get(kind, "pwsh")
    files["gsdb.json"] = read(f"gsdb-{registry}.json")
    if registry == "pwsh":
        files["constitution.md"] += "\n" + read("pwsh-controls.md")
    workflow = ".github/workflows/test.yml"
    if kind != "handoff":
        for key in ("App.csproj", "global.json", "NuGet.Config"):
            del files[key]
        dependabot = ".github/dependabot.yml"
        files[dependabot] = files[dependabot].split("  - package-ecosystem: nuget")[0]
        files[workflow] = files[workflow].split("      - uses: actions/setup-dotnet")[0]
        if kind == "preset":
            files[workflow] += read("setup-spec-kit.txt")
        files[workflow] += "      - run: " + spec["test"] + "\n"
    else:
        files[workflow] = files[workflow].replace("--test", "--self-test")
    for path in spec["files"]:
        if path in files or not re.fullmatch(r"[a-zA-Z0-9_-][a-zA-Z0-9._-]*(/[a-zA-Z0-9_-][a-zA-Z0-9._-]*)*", path):
            raise ValueError(path)
        text = read(f"apps/{kind}/{path}").replace(spec["name"], name).replace("__NAME__", name)
        files[path] = text.replace("](../../learning/", "](learning/")


def payload(c):
    validate(c)
    name, ns = c["name"], c["namespace"]
    kind = c["kind"]
    files = {
        "LICENSE": read("LICENSE", "2ecf86f5810129473ca5b336dec69decfe9ec0686ff6d0a3d995e30357b99591"),
        "global.json": '{"sdk":{"version":"11.0.101","rollForward":"disable","allowPrerelease":false}}\n',
        "NuGet.Config": "<configuration><packageSources><clear/></packageSources></configuration>\n",
        ".gitignore": "bin/\nobj/\n.env\n",
        "template.json": json.dumps({"version": "1.0.0" if kind in STARTERS else "1.1.0", "parameters": c}, sort_keys=True, indent=2) + "\n",
        "App.csproj": f"""<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <TargetFramework>net11.0</TargetFramework>
    <OutputType>Exe</OutputType>
    <AssemblyName>{name}</AssemblyName>
    <RootNamespace>{ns}</RootNamespace>
    <PackageId>{c['package']}</PackageId>
    <IsPackable>false</IsPackable>
    <Nullable>enable</Nullable>
    <ImplicitUsings>enable</ImplicitUsings>
    <TreatWarningsAsErrors>true</TreatWarningsAsErrors>
  </PropertyGroup>
</Project>
""",
        ".github/workflows/test.yml": read("workflow.txt"),
        ".github/dependabot.yml": """version: 2
updates:
  - package-ecosystem: github-actions
    directory: "/"
    schedule:
      interval: weekly
  - package-ecosystem: nuget
    directory: "/"
    schedule:
      interval: weekly
""",
        "docs/project-statistics.md": f"""# {name}

## Gesamtstatistik / Overall Statistics

<!-- project-statistics-v2:begin -->
<!-- project-statistics-v2:end -->
""",
        "docs/security/README.md": read("security.md"),
        "constitution.md": f"# {name}\n\nC# / .NET 11 · {ns}\n\n" + read("security.md"),
    }
    if kind in STARTERS:
        starter(files, c)
    elif kind in SOURCES:
        source, old, sample, answer, expected = SOURCES[kind]
        code = read(source + ".cs.txt", expected)
        files["Module.cs"] = code.replace("namespace " + old + ";", "namespace " + ns + ";")
        files["Program.cs"] = read(kind + ".txt").replace("__NS__", ns)
        files["README.md"] = (read("guide.md").replace("__NAME__", name)
                              .replace("__INPUT__", sample).replace("__ANSWER__", answer)
                              .replace("__RULE_DE__", read(kind + ".de.txt").strip())
                              .replace("__RULE_EN__", read(kind + ".en.txt").strip()))
    else:
        prefix = f"apps/{kind}/"
        files["Program.cs"] = read(prefix + "Program.cs.txt").replace("__NS__", ns).replace("__NAME__", name)
        files["README.md"] = (read(prefix + "README.md").replace("__NAME__", name)
                              .replace("](../../learning/", "](learning/"))
        workflow = ".github/workflows/test.yml"
        files[workflow] = files[workflow].replace("--test", "--self-test")
        for path in ("examples/report.json", "examples/report.schema.json", "tests/check.py"):
            files[path] = read(prefix + path)
        if kind == "inventory":
            files["examples/devices.json"] = read(prefix + "examples/devices.json")
            files[".gitignore"] += "/report.json\n"
    for number in range(1, 6):
        path = f"{LESSONS[kind]}-{number:02}/README.md"
        files["learning/" + path] = read("learning/" + path).replace("__NAME__", name)
    schema = "scripts/config/project-statistics.schema.json"
    files[schema] = (BASE / schema).read_text(encoding="utf-8")
    config = (BASE / "scripts/templates/project-statistics.config.json.tmpl").read_text(encoding="utf-8")
    files["docs/project-statistics.config.json"] = config.replace(
        "__REPOSITORY_NAME__", name).replace("__THORSTEN_LINES_PER_DAY__", "125" if c["platform"] == "net11.0" else "80")
    agent = read("agent.md")
    if kind in STARTERS:
        agent = agent.replace("dotnet run -c Release -- --test", STARTERS[kind]["test"])
    for path in AGENTS:
        files[path] = f"# {name}\n\n" + agent
    for number, (task, de, en) in enumerate([
        ("RL-SE-Checklist-Selbstpruefung", "Prüfe die Checklisten CL_01 bis CL_12 und belege jede Entscheidung.",
         "Check CL_01 through CL_12 and document each decision."),
        ("Secure-Development-Hardening", "Teste Längen- und Zahlengrenzen sowie fehlerhafte Eingaben.",
         "Test length and number limits as well as invalid input."),
        ("GSDB-Spec-Kit-Intensivpruefung", "Prüfe Preset-Versionen, Vorlagenauflösung und Agentenregeln.",
         "Verify preset versions, template resolution and agent rules.")], 1):
        files[f"Lastenheft_{task}.md"] = f"# {ns}-{number:03} · {task}\n\nOffen. {de}\n\nOpen. {en}\n"
    return files


def fingerprint(files):
    return hashlib.sha256(b"".join(k.encode() + b"\0" + hashlib.sha256(v.encode()).digest()
                                   for k, v in sorted(files.items()))).hexdigest()


def create(c, target):
    files = payload(c)
    target.mkdir(exist_ok=False)
    for k, v in files.items():
        dest = target / k
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open("x", encoding="utf-8", newline="\n") as f:
            f.write(v)
    return fingerprint(files)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", type=Path)
    parser.add_argument("parent", type=Path)
    parser.add_argument("--write", action="store_true", help="Erzeugen / create")
    parser.add_argument("--governance", action="store_true", help="Lokale Presets / local presets")
    args = parser.parse_args()
    config = json.loads(args.config.read_text(encoding="utf-8"))
    validate(config)
    out = args.parent.resolve(strict=True) / config["name"]
    digest = create(config, out) if args.write else fingerprint(payload(config))
    if args.governance and args.write:
        from governance import initialize
        initialize(out)
    print(out, digest)
