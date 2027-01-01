# Vom Inventar zur Übergabe / From inventory to handoff

[Start / Start](README.md) · [PowerShell](powershell.md) · [Q01–Q09](../../architecture/absdd-repository-template-ecosystem.md)

<div lang="de">

## Deutsch

Bei der Inventur tragen zwei Geräte dieselbe Nummer. Beginne in jedem Projekt mit der README und Aufgabe 01. Eine Vorlage ist ein Startprojekt mit Beispieldaten. Du kannst jede Vorlage einzeln nutzen. Du brauchst weder fremde Konten noch echte Gerätedaten.

### Vier neue Vorlagen der Version 1.0.0

| Projekt | Einstellung | Erste Beobachtung |
| --- | --- | --- |
| [CommandLab](command.json) | pwsh7 | Ein PowerShell-Modul bündelt Befehle. Suche INV-104 im Bericht. |
| [PresetLab](preset.json) | spec-kit | Ein Preset ist ein Regelpaket. Installiere und entferne eine Prüfliste in einer Testkopie. |
| [SandboxLab](sandbox.json) | podman | Ein Container trennt das Programm von seiner Umgebung. Prüfe, welche Zugriffe es nicht hat. |
| [HandoffLab](handoff.json) | net11.0 | Zwei Rollen übergeben eine Aufgabe. Vergleiche Bestätigung und Abbruch im Protokoll. |

### Gerätebericht lesen

JSON speichert benannte Werte als Text. CommandLab liest den [Bericht der Version 1](apps/inventory/examples/report.schema.json) von InventoryLab. Lege beide Projekte nebeneinander ab. Führe die erste Zeile in InventoryLab aus und wechsle dann in PowerShell nach CommandLab. Wähle einen freien Dateinamen.

```powershell
dotnet run -- examples/devices.json ../transfer.json
Set-Location ../CommandLab
Import-Module ./Inventory.psd1
Get-InventoryFinding -Path ../transfer.json -InventoryNumber INV-104
```

Der Befund enthält zwei Seriennummern. Prüfe auch eine leere Liste und eine falsche Formatversion. Das Übergabeprotokoll in HandoffLab hat ein eigenes Format. Verwende dort die mitgelieferten Beispiele.

### Prüfen und zurücknehmen

Nutze PowerShell ab 7.4 und für PresetLab die Spec-Kit-Befehlszeile. HandoffLab benötigt das .NET SDK 11.0.101. SandboxLab prüft mit `-CheckOnly` nur die Eingaben. Führe den vollständigen Test mit Go, Podman und Syft auf dem Testhost aus. Syft erstellt eine Liste der enthaltenen Komponenten. Gib keinen Podman-Zugang an einen Testcontainer weiter.

Erzeuge jede Vorlage zweimal. Vergleiche die SHA-256-Prüfsummen, also die digitalen Fingerabdrücke der Dateien. Teste anschließend in einer frischen Kopie die acht Regelpakete, den Geheimnisscan und die Statistik. Die fünf Aufgaben je Projekt beginnen mit gemeinsamen Grundlagen. Danach folgen Fachinformatik, IT-System-Elektronik, IT-System-Management und Digitalisierungsmanagement. Ausbildende wählen im privaten Begleitmaterial Projekt, Version und Kennung. Bewerte die Begründung und die sichere Durchführung. Die Zeitangaben dienen der Planung.

Der Level-0-Maintainer pflegt den Generator. Prüfe vor jedem Wechsel die Herkunft, Rechte und Änderungen der Dateien. Bei Fehlern verwende die letzte geprüfte Kopie und nimm die Änderung über einen eigenen Pull Request zurück.

Nach gesonderter Freigabe sind CommandLab, PresetLab, SandboxLab und HandoffLab als private GitHub-Vorlagen der Version 1.0.0 aktiv. Den [Aktivierungsstand aller acht Vorlagen](README.md#aktive-github-vorlagen) haben wir am 28.12.2026 geprüft.

</div>

<div lang="en">

## English

Two devices carry the same inventory number. Start with each project's README and exercise 01. A template is a starter project with sample data. Each project works independently. You need no other accounts or real device data.

### Four new starters at version 1.0.0

| Project | Setting | First observation |
| --- | --- | --- |
| [CommandLab](command.json) | pwsh7 | A PowerShell module groups commands. Find INV-104 in the report. |
| [PresetLab](preset.json) | spec-kit | A preset groups rules. Install and remove a checklist in a temporary project. |
| [SandboxLab](sandbox.json) | podman | A container separates the program from its environment. Check which actions it cannot perform. |
| [HandoffLab](handoff.json) | net11.0 | Two roles transfer a task. Compare acceptance and cancellation in the log. |

### Read an inventory report

JSON stores named values as text. CommandLab reads the [version 1 report](apps/inventory/examples/report.schema.json) from InventoryLab. Place both projects next to each other. In PowerShell, start the commands above in InventoryLab. Use a fresh file name. The second command changes to CommandLab. The finding contains two serial numbers. Test an empty list and an invalid version too. HandoffLab has its own log format. Use its examples.

### Check and roll back

Use PowerShell 7.4 or later and the Spec Kit command line for PresetLab. HandoffLab needs .NET SDK 11.0.101. SandboxLab checks only inputs with `-CheckOnly`. Run the full test with Go, Podman and Syft on the test host. Syft lists the components. Never expose the Podman socket to a test container.

Generate each project twice. Compare SHA-256 checksums, the digital fingerprints of the files. In a fresh copy, check the eight presets, secret scan and statistics. Each project starts with common skills. Exercises 02 to 05 cover IT specialists, IT systems electronics, IT systems management and digitalisation management. Instructors use project, version and exercise ID to find private guidance. Assess the reasoning and safe execution. Use the times for planning.

The Level 0 maintainer owns the generator. Check origin, permissions and file changes before updating. If a check fails, keep the last verified copy and revert the change in a separate pull request.

Following separate approval, CommandLab, PresetLab, SandboxLab and HandoffLab are active private GitHub templates at version 1.0.0. We checked the [status of all eight templates](README.md#active-github-templates) on 28 December 2026.

</div>
