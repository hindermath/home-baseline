# Acht Lernprojekte / Eight learning projects

[Qualifikationsvertrag / Qualification contract](../../architecture/absdd-repository-template-ecosystem.md) · [Vorversuch / Earlier experiment](../../architecture/absdd-template-lab.md) · [Tests / Tests](qualify.py)

[PowerShell 7 – Anleitung und Vergleich / Instructions and comparison](powershell.md)

[Technische Abnahme 1.0.1 / Technical acceptance 1.0.1](acceptance.md)

## Deutsch

### Aktive GitHub-Vorlagen

Eine Vorlage liefert Startdateien für ein eigenes Projekt. Am 28.12.2026 haben wir auf GitHub geprüft, dass alle acht freigegebenen Vorlagen privat und aktiv sind. Du brauchst Zugriff auf die jeweilige Vorlage. Verwende für deine Übungen eine private Kopie. Öffne in deiner Übungskopie zuerst die README und dann Aufgabe 01 in `learning/`.

| Version laut `template.json` | Aktive Vorlagen | Anleitung |
| --- | --- | --- |
| 1.1.0 | StackLab, SheetLab, InventoryLab, TerminalLab | [Einstieg und Datenaustausch](qualification-1.1.md) |
| 1.0.0 | CommandLab, PresetLab, SandboxLab, HandoffLab | [Vom Inventar zur Übergabe](qualification-stage2.md) |

Jede Vorlage enthält eine Grundaufgabe und vier Vertiefungen. Das sind insgesamt 40 Aufgaben. Ausbildende und Ausbildungsbeauftragte finden die passenden Hinweise und Musterlösungen im privaten InstructorLab über Projektname, Version und Aufgabenkennung. InstructorLab ist die Begleitbibliothek und bleibt als Vorlage deaktiviert.

### Projekte auswählen

[CommandLab, PresetLab, SandboxLab und HandoffLab](qualification-stage2.md) benötigen für die gemeinsame Prüfung PowerShell ab 7.4 und Spec Kit.

- **InventoryLab** liest eine fiktive Geräteliste und schreibt einen Bericht über doppelte Inventarnummern. Nutze `inventory.json`.
- **TerminalLab** zeigt solche Berichte an. Die Textoberfläche startet mit einem eigenen Beispiel. Nutze `terminal.json`.

Diese Vorlagen richten sich ab dem ersten Ausbildungsjahr an Fachinformatiker*innen, IT-System-Elektroniker*innen, Kaufleute für IT-System-Management und Kaufleute für Digitalisierungsmanagement.

- **StackLab** verwendet die Zeichenarten aus TinyPl0. Ein Compiler übersetzt eine Summe in Befehle. Eine virtuelle Maschine führt sie aus. Sie legt Zahlen auf einem Stapel ab und nimmt für jede Addition die obersten beiden Zahlen herunter.
- **SheetLab** verwendet den Ergebnistyp aus TinyCalc. Eine Formel addiert zu Zelle A1 mit dem Wert 10 eine ganze Zahl. Bei Fehlern gibt der Ergebnistyp die Position an.

Beide starten als kleine Konsolenprogramme. Der vollständige PL/0-Compiler, der Editor und die interaktive Tabellenoberfläche bleiben in den Originalprojekten. Eine Prüfung der Startprojekte sagt nichts über diese Oberflächen aus.

### Erzeugen und prüfen

Nutze einen geprüften, sauberen Home-Baseline-Klon, Git, Python ab 3.11 und das .NET SDK 11.0.101. Für die Vollprüfung auf macOS oder Linux brauchst du zusätzlich Bash, PowerShell 7, Spec Kit und für den Geheimnisscan Gitleaks. Spec Kit verwaltet Vorlagen und Regeln für die Projektplanung. Ein Preset bündelt solche Regeln. Starte die [Befehle](#commands) in der Wurzel des Klons. Das Beispiel nutzt einen neuen Ordner außerhalb des Klons. Die Vorschau zeigt den Zielpfad und eine Prüfsumme. Nur `--write` erzeugt das Projekt. Bei einem Fehler den unvollständigen Ordner getrennt lassen und in einem neuen Ziel beginnen.

Kopiere [compiler.json](compiler.json) oder [calculator.json](calculator.json) für eigene Einstellungen. Alle neun Werte sind Pflicht. Die Art wählt das Programm. Der Name beginnt mit einem Großbuchstaben und enthält 3 bis 32 Buchstaben oder Ziffern. Der Namensraum gruppiert Code und endet mit dem Namen. Die Paketkennung ergänzt `.Core`. Verwende für den Besitzer einen GitHub-Namen und für die geplante Adresse `https://github.com/Besitzer/Name`. Die Angaben sind Planungswerte. Es wird keine Verbindung eingerichtet. Nur private Ziele, die jeweilige Plattform aus der Konfiguration und das [Standardprofil mit acht Presets](../../../scripts/config/spec-kit-governance-presets.json) sind vorgesehen. Die Installation liest die Presets aus dem aktuellen Git-Commit der Quelle. Sie startet keine Lernreihe.

Öffne nach der Erzeugung die README im jeweiligen Ziel. Die Beispielrechnung, eine falsche Eingabe und der nächste Versuch sind mit der Tastatur ausführbar. Ausbildende prüfen, ob Lernende den Fehler erklären und das Ergebnis selbst korrigieren können.

### Betrieb und Freigabe

Level 0 pflegt Generator, Regeln und Tests. Die jeweiligen Projektverantwortlichen prüfen die Herkunft. Vor einem Update den alten Stand samt lokalen Änderungen sichern, eine neue Instanz daneben erzeugen und Änderungen an Lizenz, Code, Presets und Aktionsversionen einzeln vergleichen. Wiederhole die Vollprüfung. Bei Abweichung die alte Instanz weiterverwenden. Kopiere keine Arbeitsaufträge oder alten Prüfergebnisse über den neuen Stand. Die erzeugte Statistik wird nach dem ersten lokalen Commit mit dem zentralen [Renderer](../../../scripts/render-project-statistics.sh) erstellt. Die Vollprüfung zeigt die Reihenfolge in Wegwerfkopien.

Die [erste Abnahme von StackLab und SheetLab](acceptance.md) dokumentiert Version 1.0.1. Für neue Übungen gilt die oben genannte Version 1.1.0.

## English

### Active GitHub templates

A template provides starting files for your own project. On 28 December 2026 we verified on GitHub that all eight approved templates were private and active. You need access to the template you choose. Use a private copy for your exercises. In your practice copy, open the README first and then exercise 01 in `learning/`.

| Version in `template.json` | Active templates | Guide |
| --- | --- | --- |
| 1.1.0 | StackLab, SheetLab, InventoryLab, TerminalLab | [Getting started and exchanging data](qualification-1.1.md) |
| 1.0.0 | CommandLab, PresetLab, SandboxLab, HandoffLab | [From inventory to handoff](qualification-stage2.md) |

Each template contains one core exercise and four extensions, giving 40 exercises in total. Trainers and training supervisors can find guidance and sample solutions in the private InstructorLab library by project name, version and exercise ID. Template mode stays off for this library.

### Choose a project

[CommandLab, PresetLab, SandboxLab and HandoffLab](qualification-stage2.md) require PowerShell 7.4 or later and Spec Kit for combined checks.

- **InventoryLab** reads fictional device records and reports duplicate inventory numbers. Use `inventory.json`.
- **TerminalLab** displays reports. Its text interface starts with its own example. Use `terminal.json`.

These templates serve first-year apprentices in IT specialisation, IT systems electronics, IT systems management and digitalisation management.

- **StackLab** uses TinyPl0 token kinds. A compiler turns a sum into instructions. A virtual machine runs them. It puts numbers on a stack and takes the top two numbers for each addition.
- **SheetLab** uses the TinyCalc result type. A formula adds a whole number to cell A1, which holds 10. The result type records the position of an error.

Both are small console programs. The full PL/0 compiler, editor and interactive spreadsheet remain in their original projects. These tests do not cover those interfaces.

### Create and check

Use a trusted clean Home Baseline clone, Git, Python 3.11 or later and .NET SDK 11.0.101. Full checks on macOS or Linux also need Bash, PowerShell 7, Spec Kit and Gitleaks for secret scanning. Spec Kit manages planning templates and rules. A preset groups related rules. Run the [commands](#commands) at the root of the clone. The example uses a new folder outside the clone. Preview prints the target and checksum. Only `--write` creates the project. On failure keep partial output separate and start again in a new location.

Copy compiler.json or calculator.json to customise all nine required fields. Kind selects the program. Start the name with an uppercase letter and use 3 to 32 letters or digits. A namespace groups code and ends with the name. Append `.Core` for the package ID. Use a GitHub owner and a planned address of `https://github.com/owner/name`. These values do not connect to a remote. Only private targets, the configured platform and the linked eight-preset profile are supported. Presets come from the source Git commit. Installation starts no training series.

Open each generated README. Use the keyboard to try the example, enter an invalid value and retry. Trainers check that learners can explain and correct the error.

### Maintenance and approval

Level 0 maintains the generator, rules and tests. Project owners check provenance. Before upgrading, save the old version and local changes, create a sibling instance and compare licences, code, presets and action versions individually. Repeat full checks. Keep the old instance if results differ. Never overwrite new intake or evidence with old records. Generate statistics with the central renderer after the first local commit. The full test demonstrates this sequence in disposable copies.

The [initial acceptance of StackLab and SheetLab](acceptance.md) covers version 1.0.1. Use version 1.1.0 above for new exercises.

## Commands

```bash
mkdir ../starter-lab
python3 -B docs/examples/repository-templates/qualify.py --full
for kind in compiler calculator inventory terminal command preset sandbox handoff; do
  python3 -B docs/examples/repository-templates/create.py "docs/examples/repository-templates/$kind.json" ../starter-lab --governance
  python3 -B docs/examples/repository-templates/create.py "docs/examples/repository-templates/$kind.json" ../starter-lab --governance --write
done
```

## Historischer Prüfnachweis 1.0.0 / Historical evidence 1.0.0 · 2026-12-17

Codex · [Quelle / Source 6128f1b0](https://github.com/hindermath/home-baseline/commit/6128f1b0eee1c9114147b9a4dcdbbcc31b80f9d7) · [CI](../../../.github/workflows/repository-templates.yml) · [Sicherheit / Security](security.md) · [MIT](LICENSE)

| Prüfung / Check | StackLab | SheetLab |
|---|---|---|
| Q01 Herkunft / Origin | [TokenKind](https://github.com/hindermath/TinyPl0/blob/57bef4054aac10c95b00480de3b30f3e8152ec3a/src/Pl0.Core/TokenKind.cs) | [EvaluationResult](https://github.com/hindermath/TinyCalc/blob/702c328ef7d63078ca8f5ccb65fca5f54705d2b3/src/MicroCalc.Core/Formula/EvaluationResult.cs) |
| Q02 Parameter / Parameters | Pass · School.StackLab → Learning.LabNext | Pass · School.SheetLab → Learning.LabNext |
| Q03 Kennungen / Identity | Pass · Gitleaks, Pl0.Core | Pass · Gitleaks, MicroCalc.Core.Formula |
| Q04 Reproduktion / Reproduction | Pass · 2 × macOS, 2 × ABS-DD | Pass · 2 × macOS, 2 × ABS-DD |
| Q05 Ausführung / Execution | Pass · 2+3 → 5, Überlauf / overflow | Pass · =A1+3 → 13, Zellenfehler / cell error |
| Q06 Sicherheit und Text / Security and text | GSDB 0, Fehlercode / exit 2, DE/EN | GSDB 0, Fehlercode / exit 2, DE/EN |
| Q07 Spec Kit | 8/8, 5 Agentendateien / agent files, 3 neue Aufträge / new tasks | 8/8, 5 Agentendateien / agent files, 3 neue Aufträge / new tasks |
| Q08 Lokale Prüfung / Local check | CURRENT, CI + Dependabot konfiguriert / configured | CURRENT, CI + Dependabot konfiguriert / configured |
| Q09 Betrieb / Operations | [Anleitung / Guide](guide.md), Review separat / separate review | [Anleitung / Guide](guide.md), Review separat / separate review |

macOS 27.3 ARM64 · ABS-DD Linux ARM64 Podman, Netzwerk aus / network disabled, Quelle schreibgeschützt / read-only source · Image `291c18a12b33c2990c3b987b6dade61dc2e789d300d26dbe0b17e5cba665b536`.

- StackLab · SHA-256 `a71bdb41d7ae2fcb3a53fec46a23d9b45db9010c6caaf28284681e7370f7822c` · macOS `649617f357189bcdd64b0315bd5629875dc1c6a7` · ABS-DD `195b0d77fce5c51eb53202edb33830c1e651ac4d`
- SheetLab · SHA-256 `f4ef963f17dece96f2e515fc19bfbac45277c17e326ef8cbb9469e5c3b534dcf` · macOS `c71ed8d5f1ae8b52bcaad1cf016e8205b310c3a7` · ABS-DD `36bde42b0cc738dfc8c5fc281fc9235dc54788eb`

DE: Die Prüfsumme umfasst die Startdateien vor der Preset-Installation. Die lokalen Commit-IDs der ersten Instanz je Plattform enthalten zusätzlich die Installation und Statistik. Sie sind wegen Zeitstempeln verschieden und nach dem Test gelöscht. GSDB ist die Vorprüfung zur sicheren Entwicklung. Ein fehlendes Register führte zum Stopp. Die Textprüfung umfasst Reihenfolge, verständliche Fehler und fehlende Steuerzeichen. Sie ersetzt keinen Screenreader-Test. Die CI der Quelle prüft frische Instanzen. Für Q08 fehlen eigene gehostete Zielprüfungen, für Q09 die unabhängige Freigabe. Bei Änderungen neu prüfen.

EN: Checksums cover starting files before preset installation. Local commit IDs for the first instance per platform also include installation and statistics. They vary with timestamps and the disposable copies were deleted. GSDB is the secure development preflight. A missing registry blocked the check. Text checks cover order, clear errors and escape sequences. They do not establish screen reader behaviour. Source CI tests fresh instances. Q08 still needs hosted target checks and Q09 independent acceptance. Repeat after changes.
