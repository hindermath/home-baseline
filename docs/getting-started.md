# Erste Schritte mit home-baseline

[English version](getting-started.en.md)

## Ein Projekt für die erste Übung wählen

Level 0 liefert die gemeinsamen Werkzeuge. Level 1 bündelt Projekte in einem
Arbeitsbereich wie `RiderProjects`. Auf Level 2 löst du eine konkrete Aufgabe.
Die Regeln zum Verteilen von Skripten gehören zum Beispiel hierher. Wie eine
Tabellenformel funktioniert, erklärt TinyCalc.

Öffne die README des Projekts. Dort findest du die Werkzeuge und den Startordner.
Für die erste Orientierung in einer vorhandenen Kopie reichen Git und ein Terminal.
Gib in PowerShell 7 oder Bash `git rev-parse --show-toplevel` ein. Vergleiche den
Pfad mit dem gewünschten Projekt. Findet Git kein Repository, öffne zuerst den
Projektordner. Lege zur Fehlerbehebung kein neues Repository an.

- [TinyPl0](https://github.com/hindermath/TinyPl0) – Programmablauf und Bedingungen
- [TinyCalc](https://github.com/hindermath/TinyCalc) – Tabellenkalkulation
- [TuiVision](https://github.com/hindermath/TuiVision) – Textfenster und Tastatur
- [Show-CommandTui400](https://github.com/hindermath/Show-CommandTui400) – PowerShell-Modul und Sitzung
- [InventarWorkerService](https://github.com/hindermath/InventarWorkerService) – Inventardaten und Feldnamen
- [agent-operations-cockpit](https://github.com/hindermath/agent-operations-cockpit) – Freigaben und Eingabefehler
- [absdd-image-sandbox](https://github.com/hindermath/absdd-image-sandbox) – Host und Container

### Eine Frage aus deiner Ausbildung wählen

- Fachinformatik für Anwendungsentwicklung – Wann gibt ein PL/0-Programm dieselbe Zahl mehrfach aus?
- Fachinformatik für Systemintegration – Welche PowerShell-Version braucht das Modul?
- Fachinformatik für Daten- und Prozessanalyse – Wie heißt ein Inventarfeld nach der Umwandlung in Text?
- Fachinformatik für Digitale Vernetzung – Wie arbeiten Container und Host zusammen?
- IT-System-Elektronik – Welche Terminalgröße braucht die Anwendung?
- IT-System-Management – Welche Angaben helfen bei einer Supportanfrage?
- Digitalisierungsmanagement – Wie ersetzt du eine manuelle Rechnung durch eine Tabellenformel?

Für eine einzelne Übung geht es im gewählten Projekt weiter. Die folgende
Einrichtung ist für eine neue Kopie von Home Baseline gedacht. Wenn du bereits
eine Kopie hast, behalte sie und überspringe den Befehl `git clone`.

## Zweck und Modell

`home-baseline` trennt drei Ebenen: die versionierte Level-0-Quelle, daraus
verteilte betriebliche Dateien und ausschließlich lokalen Maschinenzustand.
Diese Trennung schützt private Daten und macht Änderungen prüfbar.

## Voraussetzungen installieren

1. Git installieren und Identität konfigurieren.
2. Auf Windows PowerShell 7, auf macOS/Linux Bash verwenden.
3. Für die jeweilige Hosting-Plattform optional `gh` oder `glab` installieren.
4. Für Spec Kit Python, `uv` und `specify-cli` nach Projektvorgabe installieren.
5. Für vollständige Prüfungen `rg`, Python 3 und `pwsh` bereitstellen.

Ein GitHub-Konto ist nur für den GitHub-Pfad oder optionale Copilot-Anmeldung
nötig. GitLab, Codeberg, Forgejo und institutionelle Git-Systeme sind ebenfalls
möglich.

## Level 0 einrichten

```bash
git clone https://github.com/hindermath/home-baseline.git ~/home-baseline-source
cd ~/home-baseline-source
bash scripts/bootstrap-workspace.sh --dry-run Ausbildung
```

Auf Windows:

```powershell
git clone https://github.com/hindermath/home-baseline.git "$HOME/home-baseline-source"
Set-Location "$HOME/home-baseline-source"
pwsh -NoProfile -File scripts/bootstrap-workspace.ps1 -WorkspaceName Ausbildung -WhatIf
```

Die Vorschau zeigt Nebenwirkungen, bevor Dateien angelegt oder Werkzeuge
installiert werden. Erst nach Prüfung wird derselbe Befehl ohne Vorschauoption
ausgeführt.

## Bestehende Projekte einordnen

- Level 0 enthält gemeinsame Workspace-Governance und wiederverwendbare Skripte.
- Level 1 gruppiert Projekte, zum Beispiel `RiderProjects` oder `C64Projects`.
- Level 2 ist ein einzelnes Produkt-, Lern- oder Preset-Repository.

Registrierung und Migration werden zuerst im Prüfmodus ausgeführt. Eine neuere
Remote-README oder bestehende Nutzeränderung darf nicht still überschrieben
werden.

## Spec Kit beginnen

Spec Kit unterstützt Specification-Driven Development, also Entwicklung aus
einer geprüften Spezifikation. Der übliche Weg ist:

1. Intake erstellen oder aktualisieren.
2. Intake unabhängig prüfen.
3. Feature spezifizieren und Unklarheiten klären.
4. Plan, Tasks und Analyse konvergieren.
5. Implementieren, validieren und nur mit passender Autorität liefern.

Die installierten Governance-Presets ergänzen diese Schritte. Ihre Priorität
bestimmt die Kompositionsreihenfolge, nicht ihre Wichtigkeit. Details stehen in
[Spec-Kit-Preset-Prioritäten](maintenance/Spec-Kit-Preset-Priorities.md).

Für den ersten Wartungslauf führt der
[Effizienzleitfaden](maintenance/agentic-workspace-efficiency-guide.md#erster-sicherer-lauf-first-safe-run)
schrittweise von der Hilfe über Check-only und Vorschau bis zur sicheren
nächsten Aktion.

## Nächste Aktion

Lernende öffnen [START-HERE](learning-units/START-HERE-FUER-LERNENDE.md). Maintainer lesen
[Source und Home Runtime](architecture/source-and-home-runtime.md), bevor sie
Dateien ändern oder synchronisieren.
