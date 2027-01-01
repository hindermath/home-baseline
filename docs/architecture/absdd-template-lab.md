# Vorlagenlabor / Template lab · 1.0

[Vier weitere Startprojekte / Four additional starters](../examples/repository-templates/qualification-stage2.md)

[Vier Lernprojekte und JSON-Austausch 1.1 / Four starters and JSON exchange 1.1](../examples/repository-templates/qualification-1.1.md)

[Zielprüfungen und VoiceOver 1.0.1 / Target checks and VoiceOver 1.0.1](../examples/repository-templates/acceptance.md)

[Startprojekte erzeugen und prüfen / Generate and test starters](../examples/repository-templates/README.md) · [Python und PowerShell 7 / Python and PowerShell 7](../examples/repository-templates/powershell.md)

[Modell / Model](absdd-repository-template-ecosystem.md) · [Inventur / Inventory](absdd-template-pilot-inventory.md) · [#418](https://github.com/hindermath/home-baseline/issues/418)

## Deutsch

Dieser Vorversuch betrifft die Referenzprojekte TinyPl0 und TinyCalc. Die offenen Punkte unten beziehen sich auf den damaligen Versuch. Die [acht aktiven GitHub-Vorlagen](../examples/repository-templates/README.md#aktive-github-vorlagen) liegen in eigenen privaten Repositories.

Eine Vorlage liefert Startdateien für ein neues Projekt. Wir prüfen, ob ein einzelner Baustein nach der Umbenennung noch funktioniert. Ein Commit ist ein gespeicherter Projektstand. Die Prüfsumme SHA-256 macht Änderungen an den Startdateien erkennbar.

Am 17.12.2026 hat Codex beide vollständigen Dateibäume aus getrennten, flachen Git-Klonen geprüft (git fsck, sauberer Arbeitsstand). Die laufende Entwicklung blieb außen vor. Beide nutzen SDK 11.0.101. Auf GitHub war das Vorlagenmerkmal jeweils aus. Offen waren die Release-Vorschläge TinyPl0 #151 und TinyCalc #149.

- **TinyPl0, 2.797 Dateien.** [TokenKind](https://github.com/hindermath/TinyPl0/blob/57bef4054aac10c95b00480de3b30f3e8152ec3a/src/Pl0.Core/TokenKind.cs) unterscheidet Zeichenarten wie Plus und Zahl. LabTokens prüft Namen und Unterschied. Die Begrenzung der Fehlermeldungen im [Parser](https://github.com/hindermath/TinyPl0/blob/57bef4054aac10c95b00480de3b30f3e8152ec3a/src/Pl0.Core/Pl0Parser.cs) bleibt projektspezifisch. Der Maintainer muss vor einer Übernahme die Eingabegrenzen und die Paketbindung der virtuellen Maschine prüfen.
- **TinyCalc, 2.493 Dateien.** [EvaluationResult](https://github.com/hindermath/TinyCalc/blob/702c328ef7d63078ca8f5ccb65fca5f54705d2b3/src/MicroCalc.Core/Formula/EvaluationResult.cs) trennt Wert und Fehlerposition. LabResults prüft beide Fälle. Die [Wiederherstellung des Terminals](https://github.com/hindermath/TinyCalc/blob/702c328ef7d63078ca8f5ccb65fca5f54705d2b3/src/MicroCalc.Tui/TerminalStateLease.cs) gehört zur Bedienoberfläche. Der Maintainer muss Abbruch, Tastatur und Screenreader getrennt testen.

**Sicherheit.** Auf macOS trennen temporäre Ordner nur die Dateien. Dieser Host-Test ist kein isolierter Sicherheitsnachweis. Der Code läuft mit deinen Rechten und kann auf Dateien, Prozesse und Netzwerk zugreifen. Prüfe vorab den Beispielcode und beide Quelldateien. Verwende für die isolierte Wiederholung ausschließlich den freigegebenen ABS-DD-Container ohne Netzwerk, mit schreibgeschützten Quellen und beschreibbarem temporärem Speicher. Stelle die Klone vor dem Containerstart bereit.

**Durchführung.** In einem leeren Ordner neben dem Home-Baseline-Klon die unten genannten Pilotklone anlegen. Aus der Wurzel von Home Baseline das geprüfte Python-Beispiel ausführen, wie unten gezeigt. Git liest nur die genannten Commits. Je Durchgang entstehen fünf Dateien in einem neuen temporären Ordner ohne Git-Historie, Remote oder Paketquellen. Nach dem Test wird er gelöscht. Vergleiche die vier Ausgabezeilen paarweise. Bei Fehlern stoppen und Quelle, Lizenz und Änderungen prüfen. Ausbildende lassen erklären, warum eine fehlende Lizenz trotz erfolgreichem Build die Übernahme verhindert.

**Befund je Pilot.** Pass gilt nur für den genannten Versuch. Offen bedeutet, dass ein Beleg fehlt und die Freigabe gesperrt bleibt.

| Kriterium | TinyPl0 | TinyCalc |
|---|---|---|
| Q01 Quelle | Pass, TokenKind und MIT-Lizenz festgelegt | Pass, EvaluationResult und MIT-Lizenz festgelegt |
| Q02 Parameter | Offen, LabTokens lokal, kein Besitzer- oder Profilwechsel | Offen, LabResults lokal, kein Besitzer- oder Profilwechsel |
| Q03 Identität | Pass für Pl0.Core und Testmarker | Pass für MicroCalc.Core.Formula und Testmarker |
| Q04 Neuerzeugung | Pass, zweimal je Plattform identisch | Pass, zweimal je Plattform identisch |
| Q05 Ausführung | Offen, Typprüfung bestanden, Compiler und Windows fehlen | Offen, Ergebnistest bestanden, Oberfläche und Windows fehlen |
| Q06 Sicherheit und Zugänglichkeit | Offen, Paketprüfung und Bedienprüfung fehlen | Offen, Terminalprüfung und Produktprüfung fehlen |
| Q07 Spec Kit | Offen, keine neue Projektkonfiguration | Offen, keine neue Projektkonfiguration |
| Q08 Automatisierung | Offen, keine Instanz mit eigener CI und Statistik | Offen, keine Instanz mit eigener CI und Statistik |
| Q09 Betrieb | Offen, unabhängige Prüfung und Upgrade fehlen | Offen, unabhängige Prüfung und Upgrade fehlen |

**Entscheidung.** Beide bleiben Referenzen. T1 ist aus, T2 und T3 bleiben gesperrt. Level 0 pflegt die Liste erlaubter Dateien und die Prüfregeln. Vor jeder Erweiterung müssen die Verantwortlichen die Änderungen, Rechte und Abhängigkeiten prüfen und die Instanzen neu erzeugen. Bei Abweichung die letzte geprüfte Version weiterverwenden. Vor einer Freigabe die offenen Zeilen durch unabhängige Prüfung schließen. Die Wartung folgt [#417](https://github.com/hindermath/home-baseline/pull/417). Der ausstehende Dependabot-Versuch [#420](https://github.com/hindermath/home-baseline/issues/420) zählt hier nicht als Nachweis.

### Prüfgrenzen

Das Labor nutzt nur die .NET-Standardbibliothek. Die feste Dateiliste und die Abbruchtests prüfen sichere Übernahme und Eingaben nach NIST SSDF und CWE Top 25. Die GSDB-Prüfung zur sicheren Entwicklung betrifft nur Home Baseline. Es gibt keinen Webdienst, keine Auslieferung, keine KI-Laufzeit und keinen Cloud-Betrieb. Deshalb entfallen hier Webtests (ASVS), Stücklisten (SBOM, AI-SBOM), Schwachstellenbewertungen für Lieferungen (VEX) und Cloud-Prüfungen (BSI C3A/C5). Das ist keine Aussage über die Sicherheit des Container-Images. Überschriften, Tabellenköpfe und Textalternativen unterstützen WCAG 2.2 AA. Ein praktischer Screenreader-Test steht aus.

## English

This early experiment covers the reference projects TinyPl0 and TinyCalc. The open items below refer to that experiment. The [eight active GitHub templates](../examples/repository-templates/README.md#active-github-templates) have their own private repositories.

A template supplies starting files for a new project. We test whether one component still works after renaming it. A commit records a project version. A SHA-256 checksum reveals changes to the starting files.

On 17 December 2026 Codex inspected both complete file trees in separate shallow clones (git fsck, clean working trees). Both pinned SDK 11.0.101. Both template flags were off. Only release proposals TinyPl0 #151 and TinyCalc #149 were open. No active development checkout was used.

- **TinyPl0, 2,797 files.** LabTokens checks the name of the plus token and distinguishes it from a number. The parser limits diagnostic messages. Its maintainer must test input limits and virtual machine package compatibility separately.
- **TinyCalc, 2,493 files.** LabResults checks the value on success and the error position on failure. The interface owns terminal recovery. Its maintainer must test interruption, keyboard use and screen readers separately. The source links above identify both revisions.

**Safety.** On macOS temporary folders separate files only. This host test supplies no sandbox evidence. Code runs with your permissions and can access files, processes and the network. Review the example and both source files first. For isolated reproduction use only the approved ABS-DD container with networking disabled, read-only sources and writable temporary storage. Prepare clones before starting the container.

**Instructions.** Use a clean parent folder with Home Baseline and the two sibling clones shown below. From the Home Baseline root, run the reviewed Python example as shown. Git reads only the listed revisions. Each run creates five files in a fresh temporary directory without history, remote or package feeds and removes it afterwards. Compare the four output lines in pairs. Stop on errors and review source, licence and changes. Trainers can ask why a missing licence blocks reuse even if the build succeeds.

**Results for each pilot.** Pass applies only to this experiment. Open means missing evidence blocks approval.

| Criterion | TinyPl0 | TinyCalc |
|---|---|---|
| Q01 Source | Pass, pinned TokenKind and MIT licence | Pass, pinned EvaluationResult and MIT licence |
| Q02 Parameters | Open, local LabTokens only, no owner or profile change | Open, local LabResults only, no owner or profile change |
| Q03 Identity | Pass for Pl0.Core and test markers | Pass for MicroCalc.Core.Formula and test markers |
| Q04 Generation | Pass, identical twice per platform | Pass, identical twice per platform |
| Q05 Execution | Open, type check passed, compiler and Windows missing | Open, result check passed, interface and Windows missing |
| Q06 Security and accessibility | Open, package and interaction checks missing | Open, terminal and product checks missing |
| Q07 Spec Kit | Open, no new project configuration | Open, no new project configuration |
| Q08 Automation | Open, no instance CI or statistics | Open, no instance CI or statistics |
| Q09 Operations | Open, independent review and upgrade missing | Open, independent review and upgrade missing |

**Decision.** Both remain references. T1 is off, T2 and T3 remain blocked. Level 0 maintains the file list and rules. For each extension, maintainers review changes, rights and dependencies and regenerate both instances. Keep the last verified version on drift. Resolve open rows with independent review before promotion. Maintenance follows #417. The pending Dependabot trial #420 supplies no evidence here.

### Limits

The lab uses only the .NET standard library. File restrictions and rejection tests address secure reuse and input handling under NIST SSDF and CWE Top 25. The secure development check (GSDB) covers Home Baseline only. No web service, distribution, AI runtime or cloud operation is involved. Web verification (ASVS), bills of materials (SBOM, AI-SBOM), release vulnerability assessments (VEX) and cloud assessments (BSI C3A/C5) are therefore outside this lab. This makes no claim about container image safety. Headings, table headers and text alternatives support WCAG 2.2 AA. Screen reader testing remains open.

## Prüfprotokoll / Test record

- macOS 27.3 ARM64 und / and ABS-DD Linux ARM64, .NET SDK 11.0.101, Release, 8/8. ABS-DD Podman, read-only, network none, image `291c18a12b33c2990c3b987b6dade61dc2e789d300d26dbe0b17e5cba665b536`.
- Erwartete Ablehnungen / Expected rejections: leerer Name / empty name, Pfad / path, Zusatzdatei / extra file, fehlende Lizenz / missing licence, Testgeheimnis / mock secret, alte Kennung / old identity, geänderter Inhalt / changed content.
- SHA-256 vor Build / before build, Dateiname / filename + NUL + SHA-256 (binär / binary), sortiert / sorted. Keine Instanz-Commits / no instance commits.
- LabTokens `836812585253ff8dbb5d510ff73a9d25ee549eb38cf0e682ee251bf08473e2b1`
- LabResults `57c47e79d0589183c9313dbc365bb6341bbc04369d80f9162cc59b64b0257e49`

### PowerShell 7

DE: Lege die beiden unten genannten Klone separat neben dem Home-Baseline-Klon an. Der Befehl liest nur die festgelegten Commits. Die vier Ausführungen nutzen temporäre Projektordner. Die Sicherheitshinweise für Host und ABS-DD gelten auch hier.

EN: Place the two separate clones listed below beside the Home Baseline clone. The command reads only the pinned commits. Four runs use temporary project folders. The same host and ABS-DD safety guidance applies.

```powershell
$lab = './docs/examples/repository-templates/Test-TemplateLab.ps1'
& $lab -SourceParent .. -WhatIf
& $lab -SourceParent ..
```

### Python

```bash
git clone https://github.com/hindermath/TinyPl0.git ../TinyPl0
git clone https://github.com/hindermath/TinyCalc.git ../TinyCalc
awk '/^```python$/{p=1; next} /^```$/{p=0} p' docs/architecture/absdd-template-lab.md | python3 -
```

```python
from hashlib import sha256
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory
import os, re

def digest(files):
    return sha256(b"".join(k.encode()+b"\0"+sha256(v).digest()
                           for k,v in sorted(files.items()))).hexdigest()

def verify(files, expected):
    if set(files) != {"LICENSE","Module.cs","Program.cs","Lab.csproj","NuGet.Config"}:
        raise ValueError("files")
    if any(re.search(rb"TinyPl0|Pl0\.|TinyCalc|MicroCalc|SECRET_TEST|/Users/|https://github\.com",v)
           for v in files.values()):
        raise ValueError("identity")
    if digest(files) != expected:
        raise ValueError("drift")

def reject(reason, fn, *args):
    try:
        fn(*args)
    except ValueError as exc:
        if str(exc) == reason:
            return
        raise
    raise RuntimeError(reason)

def create(name, old, module, test):
    if not re.fullmatch("Lab[A-Z][A-Za-z0-9]{0,28}", name):
        raise ValueError("name")
    if module.count("namespace "+old+";") != 1:
        raise ValueError("namespace")
    return {"LICENSE":license_bytes,
            "Module.cs":module.replace("namespace "+old+";", "namespace "+name+";").encode(),
            "Program.cs":f"using {name};\nreturn ({test}) ? 0 : 1;\n".encode(),
            "Lab.csproj":f'<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><TargetFramework>net11.0</TargetFramework><OutputType>Exe</OutputType><AssemblyName>{name}</AssemblyName><PackageId>{name}</PackageId><IsPackable>false</IsPackable><Nullable>enable</Nullable></PropertyGroup></Project>'.encode(),
            "NuGet.Config":b"<configuration><packageSources><clear/></packageSources></configuration>"}

for repo,rev,path,source,old,name,test in [
    ("TinyPl0","57bef4054aac10c95b00480de3b30f3e8152ec3a",
     "src/Pl0.Core/TokenKind.cs","313011769b1f6517d9ddd0d144a4222a9158850f33a5a71990357e61660b70bb",
     "Pl0.Core","LabTokens",'System.Enum.GetName(TokenKind.Plus) == "Plus" && TokenKind.Plus != TokenKind.Number'),
    ("TinyCalc","702c328ef7d63078ca8f5ccb65fca5f54705d2b3",
     "src/MicroCalc.Core/Formula/EvaluationResult.cs","b0c3d690cc06f447521831acb5bed93779fd7e8294f9e0bdfae2dd66a834d329",
     "MicroCalc.Core.Formula","LabResults",
     'EvaluationResult.Ok(7,true) is { Success:true, Value:7, IsFormula:true } && EvaluationResult.Failed("x",2) is { Success:false, ErrorPosition:2 }')]:
    def read(file, expected):
        data = check_output(["git","-c","safe.directory="+str(Path("..",repo).resolve()),
                             "-C","../"+repo,"show",rev+":"+file])
        if sha256(data).hexdigest() != expected:
            raise ValueError(file)
        return data
    license_bytes = read("LICENSE","2ecf86f5810129473ca5b336dec69decfe9ec0686ff6d0a3d995e30357b99591")
    module = read(path,source).decode()
    for bad in ("","../LabX"):
        reject("name",create,bad,old,module,test)
    baseline = digest(create(name,old,module,test))
    expected = {"LabTokens":"836812585253ff8dbb5d510ff73a9d25ee549eb38cf0e682ee251bf08473e2b1",
                "LabResults":"57c47e79d0589183c9313dbc365bb6341bbc04369d80f9162cc59b64b0257e49"}
    if baseline != expected[name]:
        raise ValueError("payload")
    for i in range(2):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            for k,v in create(name,old,module,test).items():
                (root/k).write_bytes(v)
            files = {f.name:f.read_bytes() for f in root.iterdir()}
            verify(files,baseline)
            reject("files",verify,dict(files,extra=b""),baseline)
            reject("files",verify,{k:v for k,v in files.items() if k!="LICENSE"},baseline)
            for marker in (b"SECRET_TEST",old.encode()):
                reject("identity",verify,dict(files,**{"Module.cs":marker}),baseline)
            reject("drift",verify,dict(files,**{"Program.cs":b""}),baseline)
            sdk = check_output(["dotnet","--version"],cwd=root,text=True).strip()
            if sdk != "11.0.101":
                raise RuntimeError(f"SDK 11.0.101 required, found {sdk}")
            run(["dotnet","run","--project","Lab.csproj","-c","Release","--disable-build-servers"],
                cwd=root,check=True,env=dict(os.environ,DOTNET_CLI_TELEMETRY_OPTOUT="1"))
            print(name,i+1,baseline,flush=True)
```
