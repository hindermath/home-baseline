# PowerShell 7 für die Startprojekte / PowerShell 7 for the starters

[Zielprüfungen und VoiceOver 1.0.1 / Target checks and VoiceOver 1.0.1](acceptance.md)

[Acht Lernprojekte / Eight learning projects](README.md) · [Labor / Lab](../../architecture/absdd-template-lab.md) · [Modul / Module](RepositoryTemplate.psm1)

## Deutsch

Für alle vier IHK-IT-Berufe ab dem ersten Lehrjahr. Ein Skript führt mehrere Arbeitsschritte aus. Ein Modul stellt die gleichen Befehle in deiner laufenden PowerShell bereit. Die vier Werkzeuge verwenden die gleichen Eingaben wie die Python-Versionen. Du brauchst PowerShell ab 7.4 und Spec Kit, Git und das .NET SDK 11.0.101. Für die Vollprüfung brauchst du zusätzlich PowerShell 7 im Suchpfad und Spec Kit mit Preset-Unterstützung. Ein Preset bündelt Regeln. Spec Kit kann selbst eine Python-Laufzeit benötigen. Die PowerShell-Werkzeuge rufen keine Python-Vorlage auf.

1. Beginne in der Wurzel eines sauberen, geprüften Home-Baseline-Klons. Erstelle einen neuen Zielordner außerhalb des Klons. Der Beispielblock unten nutzt alle acht mitgelieferten JSON-Konfigurationen. JSON speichert Einstellungen als benannte Werte.
2. Prüfe mit `-WhatIf` die Zielpfade. Ohne `-Write` zeigt der Generator nur Pfad und SHA-256 an. Diese Prüfsumme ändert sich, sobald sich ein Dateiname oder der Inhalt ändert. Vergleiche sie mit dem [Nachweis](README.md). Andere Namen erzeugen andere Prüfsummen.
3. Verwende `-Write` für die Erzeugung. Mit `-Governance` installiert der Generator zusätzlich die acht Presets aus dem Quellstand. Für eine frische Instanz ohne diesen Schalter kannst du die Installation separat ausführen. Bestehende Ziele oder vorhandene Regeln werden nicht überschrieben. Nach einem Fehler die Ausgabe getrennt lassen, die Ursache prüfen und einen neuen Ordner verwenden.
4. Öffne die README des erzeugten Projekts. Rechne das Beispiel selbst und teste danach eine falsche Eingabe. Ausbildende prüfen, ob Lernende den Fehlertext erklären und den nächsten Schritt ohne Maus ausführen können. Alle wichtigen Ergebnisse stehen als Text bereit. Die Prüfung umfasst Tastatureingaben und lesbare Textausgabe, keine Bestätigung der Sprachausgabe eines Screenreaders.

## English

For all four IT occupations from the first training year. A script runs a sequence of steps. A module provides the same commands in your current PowerShell session. These tools accept the same inputs as the Python versions. Use PowerShell 7.4 or later, Spec Kit, Git and .NET SDK 11.0.101. Full verification also needs pwsh on the search path and Spec Kit with preset support. A preset groups rules. Spec Kit itself may require Python. The PowerShell tools do not invoke the Python starters.

1. Start at the root of a clean, trusted Home Baseline clone. Create a new parent folder outside the clone. The commands below use all eight supplied JSON configurations. JSON stores settings as named values.
2. Preview targets with `-WhatIf`. Without `-Write` the generator only reports the path and SHA-256. This checksum changes when file names or contents change. Compare it with the [record](README.md). Different names produce different checksums.
3. Use `-Write` to create the project. Add `-Governance` to install all eight presets from the source revision. You may install them separately on a fresh instance created without this switch. Existing targets and rules are protected. Keep partial output separate after a failure, investigate and start in a new folder.
4. Read the generated README. Predict the example result and try invalid input. Trainers check that learners can explain the text and retry without a mouse. Results use plain text. Keyboard and text checks do not confirm spoken screen reader output.

## Befehle / Commands

| Python | PowerShell | Zweck / Purpose |
|---|---|---|
| [create.py](create.py) | [New-RepositoryTemplate](New-RepositoryTemplate.ps1) | Vorschau und Erzeugung / Preview and creation |
| [governance.py](governance.py) | [Initialize-TemplateGovernance](Initialize-TemplateGovernance.ps1) | Einmalig Regeln installieren / Install rules once |
| [qualify.py](qualify.py) | [Test-RepositoryTemplate](Test-RepositoryTemplate.ps1) | Testkopien prüfen und entfernen / Verify and remove disposable copies |
| Labor #419 / Lab #419 | [Test-TemplateLab](Test-TemplateLab.ps1) | Historische Bausteine prüfen / Check historical components |

```powershell
$ErrorActionPreference = 'Stop'
$tools = './docs/examples/repository-templates'
Import-Module "$tools/RepositoryTemplate.psm1"
Get-Help New-RepositoryTemplate -Full
$parent = (New-Item -ItemType Directory -Path ../starter-ps).FullName
foreach ($kind in 'compiler','calculator','inventory','terminal','command','preset','sandbox','handoff') {
    New-RepositoryTemplate -Config "$tools/$kind.json" -Parent $parent -Write -WhatIf
}
Test-RepositoryTemplate -Full -WhatIf
```

Nach der Vorschau in derselben Sitzung / After preview in the same session

```powershell
foreach ($kind in 'compiler','inventory','terminal','command','preset','sandbox','handoff') {
    New-RepositoryTemplate -Config "$tools/$kind.json" -Parent $parent -Write -Governance
}
New-RepositoryTemplate -Config "$tools/calculator.json" -Parent $parent -Write
Initialize-TemplateGovernance -Target "$parent/SheetLab" -WhatIf
Initialize-TemplateGovernance -Target "$parent/SheetLab"
Test-RepositoryTemplate -Full
```

## Q01–Q09

DE: Q01–Q04 vergleichen die festgelegten Quelldateien und die MIT-Lizenz, alle Startdateien, neue Namen und beide Prüfsummen vor der Installation. Q05–Q07 prüfen Programme, Eingabefehler, Regeln zur sicheren Entwicklung (GSDB), Presets und die Auflösung der Vorlage für die Abhängigkeitsprüfung. Die Vollprüfung entfernt das Preset-Register kurzzeitig in einer Wegwerfkopie und erwartet eine Ablehnung. Git-Commits entstehen nur in diesen Testkopien. Q08 prüft die lokale Statistik nach der Erzeugung. Q09 umfasst Hilfe, Bedienung und den [Rückweg](README.md). Prüfungen im eigenen Ziel-Repository und die unabhängige Freigabe bleiben getrennt.

EN: Q01–Q04 compare pinned source files and MIT licence, all starter files, new names and both checksums before installation. Q05–Q07 cover programs, invalid inputs, secure development rules (GSDB), presets and dependency audit template resolution. Full verification temporarily removes the preset registry from a disposable copy and expects rejection. Only test copies receive Git commits. Q08 checks local statistics after creation. Q09 covers help, usage and [rollback](README.md). Hosted target checks and independent acceptance remain separate.

DE: Für den direkten Vergleich werden Python ab 3.11 und Pester 5.7.1 benötigt. Für den Geheimnisscan muss Gitleaks im Suchpfad sein. Prüfe den Exitcode und die Zusammenfassung. Ein abgebrochener Lauf gilt nicht als bestanden.

EN: Direct comparison requires Python 3.11 or later and Pester 5.7.1. Put Gitleaks on the search path for secret scanning. Check the exit code and summary. Interrupted runs do not count as passing.

```powershell
Import-Module Pester -RequiredVersion 5.7.1
$result = Invoke-Pester "$tools/RepositoryTemplate.Tests.ps1" -PassThru
if ($result.Result -ne 'Passed') { throw 'Testfehler / Test failure' }
```
