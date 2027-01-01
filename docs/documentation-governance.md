# Dokumentations-Governance / Documentation Governance

## Zweck / Purpose

Eine **Dokumentationsauswirkung** beschreibt, ob eine technische oder
fachliche Änderung Dokumentation ändern muss. Die Entscheidung wird im
Feature, in den Aufgaben und im Pull Request festgehalten. So hängt aktuelle
Dokumentation nicht vom Gedächtnis einzelner Personen oder Agenten ab.

*A **documentation impact** states whether a technical or professional change
must update documentation. The decision is recorded in the feature, tasks, and
pull request so current documentation does not depend on individual memory.*

## PDF und Web / PDF and web

Für alle Projekte auf Level 0, 1 und 2 gilt der [Gestaltungsstandard für PDF
und Web](documentation-style.md), sobald sie Dokumentation in einem dieser
Formate erzeugen. Das Projektteam prüft die Ausgabe bei Änderungen an Inhalt,
Vorlage, Schriften oder Werkzeugen. Die inhaltliche Verantwortung bleibt beim Projekt.

All Level 0, 1 and 2 projects must follow the [PDF and web style guide](documentation-style.md#english)
when they produce documentation in either format. Project teams check the output
after content, template, font or tool changes. They retain ownership of the content.

## Programmierhandbücher / Programming handbooks

Der [Lernteil](programming-handbooks.md) ist in jedem neuen oder neu
aufgelegten Programmierhandbuch verbindlich, auch in reinen Textausgaben.
Prüfe für macOS, Windows und Linux/Ubuntu die Wege vom Schnellstart bis
zu den Lösungen. Der Level-0-Maintainer pflegt den Standard. Die Projektteams
pflegen die Beispiele und belegen ihre Prüfungen je Plattform.

The [practice section](programming-handbooks.md#english) is mandatory in
every new or revised programming handbook, including text-only editions.
Check each path from quick start to answers for macOS, Windows and
Linux/Ubuntu. The Level 0 maintainer owns the standard. Project teams
maintain the examples and record checks for each platform.

## Vier Entscheidungen / Four Decisions

| Entscheidung | Wann? | Pflichtnachweis |
|---|---|---|
| `UpdateRequired` | Eine aktuelle Aussage, Anleitung oder Schnittstelle ändert sich. | Betroffene Dokumente und Validierung im selben PR |
| `NoUpdateRequired` | Geprüfte Dokumentationsflächen bleiben sachlich richtig. | Kurze Begründung und geprüfter Bereich |
| `GeneratedUpdate` | Dokumente werden aus einer Quelle erzeugt. | Kanonische Quelle, Renderer und neu erzeugte Ableitungen |
| `FollowUp` | Die notwendige Arbeit überschreitet den genehmigten Scope. | Owner, Risiko, Frist, Wiedervorlage, Evidence und Scope-Grund |

*The same four outcomes distinguish current updates, justified no-change,
generated output, and bounded later work. Security, usage, or breaking-change
documentation needs explicit accepted-risk evidence before it may be deferred.*

## Ebenen und Verantwortung / Levels and Ownership

| Ebene | Verantwortung | Beispiele | Prüfpunkt |
|---|---|---|---|
| Level 0 | Gemeinsame Regeln und wiederverwendbare Abläufe | Constitution, zentrale Templates, Flottenregister | Gilt die Regel für alle registrierten Repositories? |
| Level 1 | Zusammensetzung eines Arbeitsbereichs | Workspace-README, gemeinsame Betriebsanleitung | Stimmen enthaltene Projekte und gemeinsame Commands? |
| Level 2 | Produkt- und Laufzeitwahrheit | API, Build/Test, Bedienung, A11Y, Plattformgrenzen | Stimmt die Aussage mit Code und validiertem Verhalten überein? |

Die Ebenen kopieren nicht pauschal denselben Text. Jede Information bleibt bei
ihrer **Source of Truth**, also ihrer verbindlichen Quelle. Andere Dokumente
verlinken oder werden deterministisch daraus erzeugt.

*The levels do not copy identical text everywhere. Information remains with
its **source of truth**, its authoritative source. Other documents link to it
or are generated deterministically.*

## Ownership-Matrix

| Dokumentfamilie | Source of Truth | Owner | Trigger | Ableitung | Validator / Review | Wiedervorlage |
|---|---|---|---|---|---|---|
| Normative Governance | `constitution.md` | Level-0 Maintainer | Neue verbindliche Regel | `.specify/memory/constitution.md` synchron | Homogeneity und Review | Bei jeder Governance-Änderung |
| Spec-Kit Workflow | `.specify/templates/` | Spec-Kit Maintainer | Neuer Pflichtnachweis | Agent-/Command-Oberflächen | `specify check`, Paritätsprüfung | Bei Preset- oder Template-Update |
| Skriptreferenz | `scripts/config/script-catalog.json` und Skripte | Script Maintainer | Skript hinzugefügt/geändert | `docs/scripts/*.md` | `render-script-reference.*` | Bei jeder Skriptänderung |
| Projektstatistik | `docs/project-statistics.config.json` und Git-Historie | Repository Maintainer | Feature-/Lieferabschluss | `docs/project-statistics.md` | `render-project-statistics.*` | Nach jedem Feature |
| Programmierhandbücher | [Lernteil](programming-handbooks.md) und Projektquellen | Level 0 und Projektteam | Neue Ausgabe, Werkzeug- oder Plattformwechsel | Schnellstart, Übungskopie, Handbuch und Lösungen | Plattformvergleich und A11Y-Prüfung | Vor jeder Ausgabe |
| Produktdokumentation | Level-2-Code und validiertes Verhalten | Produktteam | Runtime, API, Command oder UX ändert sich | README, Guides, API-Doku | Produkt-, Link- und A11Y-Gates | Vor Merge und Release |
| Lernmaterial | Blueprint, Register und Rahmenlehrplan-Mapping | Lehrende und Maintainer | Lernziel oder Referenz ändert sich | Unit- und ZIP-Pakete | Lernpaket- und A11Y-Gates | Vor Veröffentlichung |
| Security Evidence | `docs/security/` und reale Gates | Security Owner | Trust-, Release-, Cloud- oder Risikogrenze ändert sich | Checklists, ADR, PR-Evidence | Security Review | Nach Trigger oder Frist |

## Durchführung / Procedure

1. Schon bei der Planung betroffene Abläufe und Dokumente ermitteln.
   Vom Einstieg aus Verweisen zu Anleitungen, Beispielen, Vorlagen,
   generierten Referenzen und allen Sprachfassungen folgen.
2. Zielgruppen bestimmen: Lernende, tägliche Nutzende,
   Maintainer/KI-Agenten oder Prüfung/Fehleranalyse. Zusätzlich mindestens einen
   betroffenen Leserpfad benennen, zum Beispiel Einstieg, Voraussetzungen,
   Vertiefung und nächste sichere Aktion.
3. Kanonische Quelle, Owner, Dokumentklasse und Navigationseinfluss bestimmen.
4. Genau eine der vier Entscheidungen wählen.
5. Sprachstrategie, Sprachpartner, Plattform- und Beispielnachweis ergänzen.
6. Repository-spezifische Distributionsklasse und Sync-Bedarf festhalten. Die
   Home Baseline verwendet beispielsweise `homeRuntime`, `sourceOnly` und
   `machineLocal`; andere Repositories behalten ihren eigenen Vertrag.
7. Quellen statt generierter Ableitungen ändern.
8. Vor Abschluss den vollständigen Diff mit der Planung abgleichen. Auch
   ungeplant betroffene Dokumente in derselben Änderung aktualisieren.
   Link-, Renderer-, A11Y-, Plattform- und Fachprüfungen für den endgültigen
   Umfang ausführen. Bleibt alles aktuell, geprüfte Bereiche und Grund nennen.
9. Evidence und Re-Evaluation-Trigger festhalten und im Pull Request prüfen.

*During planning, follow links from entry points to guides, examples, templates,
generated references and all language versions. Repeat this review against
the final diff, including unplanned changes. Update and verify affected documents
in the same change. If they remain accurate, name the areas checked and explain why.
Record the affected audience and at least one concrete reader path, canonical
source and owner, navigation impact, document class, language strategy and
partner, platform and example proof, repository-specific distribution and sync
need, evidence, and reevaluation trigger. Keep semantic review separate from
deterministic validation.*

## Leserpfade und Progressive Disclosure / Reader Paths and Progressive Disclosure

**Progressive Disclosure** bedeutet: Der erste Einstieg zeigt Zweck,
Voraussetzungen, Sicherheitsgrenzen und genau eine sichere nächste Aktion.
Vertiefende Erklärungen folgen über beschreibende Links. Ein Leserpfad muss
Voraussetzungen, Reihenfolge, tiefe Referenzen und nächste Aktion nennen.

Große Dokumente werden nach Aufgabe und Zielgruppe getrennt, wenn eine
gemeinsame Datei Orientierung oder Sprachpflege erschwert. In diesem Fall
bleibt Deutsch der primäre Einstieg und eine nach Repository-Regel benannte
englische Partnerdatei, zum Beispiel `README.EN.md`, bietet einen inhaltlich
gleichwertigen Pfad. Beide Dateien verlinken gegenseitig.
Kurze Dokumente dürfen Deutsch zuerst und Englisch danach enthalten.
Repository-eigene Homogeneity-Prüfungen müssen deklarierte Partnerdateien als
Paar erkennen. Können sie das noch nicht, entsteht ein Tooling-Follow-up statt
einer künstlichen Sprachduplizierung innerhalb jeder Partnerdatei.

*Progressive disclosure keeps purpose, prerequisites, safety boundaries, and
one safe next action at the first entry. Detailed explanation follows through
descriptive links. Split large documents by task and audience when one file
harms orientation or language maintenance; paired language files remain
semantically equivalent and link to each other. Repository homogeneity checks
must recognize declared language pairs; otherwise record a tooling follow-up
instead of duplicating both languages inside every partner file.*

## Preset-Dokumentation für Lernende / Preset documentation for learners

Diese Regel gilt für die Preset-Familie auf Windows, macOS und Linux.
Sie richtet sich ab dem ersten Ausbildungsjahr an alle vier IHK-IT-Berufe,
also an Fachinformatiker*innen (Anwendungsentwicklung, Systemintegration, Daten- und Prozessanalyse, Digitale Vernetzung), IT-System-Elektroniker*innen, Kaufleute für IT-System-Management und Kaufleute für Digitalisierungsmanagement.

1. Beginne mit einer Aufgabe aus der Praxis. Erkläre Fachbegriffe beim ersten Gebrauch. Setze keine Erfahrung mit Spec Kit voraus. Schreibe auf CEFR B2.
2. Stelle Deutsch vor Englisch. Teile lange Texte in verlinkte Sprachfassungen auf. Halte Aufgaben, Beispiele, Grenzen und Fehlerhilfe in beiden Sprachen gleich.
3. Nenne den Startordner, die Voraussetzungen und die passende Shell. Trenne Terminalbefehle von Eingaben für den KI-Assistenten. Zeige das erwartete Ergebnis und einen sicheren nächsten Schritt bei Fehlern.
4. Vergleiche README, Anleitungen, Paketbeschreibung und Beispiele mit den tatsächlich angebotenen Befehlen. Prüfe bei mehreren Presets auch Abhängigkeiten und Reihenfolge. Unterscheide Quellversion, Projektprofil und installierten Stand. Kennzeichne ältere Nachweise mit ihrer Version.
5. Prüfe die anwendbaren Kriterien der [WCAG 2.2 Level AA](https://www.w3.org/TR/WCAG22/). Verwende klare Überschriften, verständliche Linktexte und gleichwertige Textalternativen. Prüfe Tastatur und Lesereihenfolge in der angezeigten Fassung. Halte geprüfte und offene Punkte getrennt fest.

This rule covers the preset family on Windows, macOS and Linux.
It applies from the first year of training in all four IHK IT occupations,
including IT specialists (application development, systems integration, data and process analysis, digital networking), IT systems electronics technicians, IT systems management trainees and digitalisation management trainees.

1. Start with a practical task. Explain terms at first use. Assume no knowledge of Spec Kit. Write at CEFR B2.
2. Put German first and English second. Split long texts into linked language editions. Keep tasks, examples, limits and troubleshooting equivalent.
3. State the starting folder, requirements and shell. Separate terminal commands from AI assistant prompts. Show the expected result and a safe next step on failure.
4. Check the README, guides, package description and examples against available commands. For multiple presets, check dependencies and order too. Distinguish source version, project profile and installed version. Label earlier evidence by version.
5. Check applicable WCAG 2.2 Level AA criteria. Use clear headings, descriptive links and equivalent text alternatives. Check keyboard navigation and reading order in the rendered document. Record tested and outstanding items separately.

## Source und Distribution / Source and Distribution

Jedes Repository benennt seine eigene kanonische Quelle und den zugehörigen
Default-Branch. Eine getrennte Runtime-, Installations- oder Deployment-Kopie
gilt nur, wenn der Repository-eigene Vertrag sie ausdrücklich definiert.
Dokumentation darf weder Level-0-Pfade noch Distributionsklassen allein wegen
ähnlicher Dateinamen auf andere Repositories übertragen.

Für die Home Baseline gelten zusätzlich diese lokalen Klassen:

- `homeRuntime`: kanonisch in Level-0 ändern und nach Lieferung
  manifestgesteuert nach `~/` synchronisieren;
- `sourceOnly`: direkt aus der Level-0-Quelle lesen; kein Home-Sync;
- `machineLocal`: nur lokal halten; keine implizite Remote-Autorität.

Konkrete Home-Runtime-Mitglieder werden ausschließlich im Level-0-Repository
Home Baseline aus `scripts/config/home-sync-manifest.json` abgeleitet. Dieser
Pfad ist in anderen Repositories keine lokale Datei. Andere Repositories
behalten ihre eigenen Begriffe sowie Build-, Installations-, Deployment- oder
Lernreihenverträge. Eine Dokumentationsänderung erweitert keine technische
Propagations- oder Runtime-Zielmenge.

*Each repository names its own canonical source and default branch. A separate
runtime, installation, or deployment copy exists only when the repository's
own contract defines it. The Home Baseline additionally uses `homeRuntime`,
`sourceOnly`, and `machineLocal`; these terms and its paths are not universal.
Its `scripts/config/home-sync-manifest.json` path belongs to the Level-0 Home
Baseline repository and is not a local path in other repositories.
Documentation changes do not expand technical propagation or runtime targets.*

Deterministische Validatoren prüfen Struktur, Pfade, Hashes und Pflichtfelder.
Sie können nicht beweisen, dass ein Satz fachlich wahr ist. Dafür bleiben
Review und ausführbare Nachweise erforderlich.

*Deterministic validators check structure, paths, hashes, and required fields.
They cannot prove that a statement is professionally true; review and
executable evidence remain necessary.*

## Pflichtprüfung im Pull Request / Required pull request check

**DE** Starte im Stammverzeichnis des Quellklons. Prüfe während der Planung
Einstiege, Beispiele, Sprachpartner und Vorlagen. Committe die fachlichen
Änderungen und die betroffenen Dokumente. Erzeuge danach das Inventar mit
Git, Python 3 und der unten gezeigten Shell. Übernimm aus dem Inventar
`changedPaths` und `changeSetSha256` in `.github/documentation-impact.json`.
Verwende das [Beispiel für Schema 1.2](../scripts/tests/documentation-impact/fixtures/current.json)
als Struktur und ersetze die Beispieldaten durch Deine Prüfung. Ergänze alle
`reviewCandidates` aus der Zuordnung in `.github/documentation-paths.json`
und weitere geprüfte Dokumente in `reviewedDocuments`. Halte Planung und
abschließende Prüfung getrennt fest. Committe den Nachweis, lasse beim
erneuten Aufruf den Inventarschalter weg und markiere im PR pro Änderung
genau die passende Entscheidung. Wiederhole dies bei jedem neuen Diff.

**EN** Start at the source checkout root. Review entry points, examples,
translations and templates during planning. Commit work and affected guides.
Use Git and Python 3 to inventory the changes. Copy the path list and digest
into the evidence file above. Replace fixture values with actual results.
Review mapped candidates plus any additional guides and compare the final
diff with the plan. Commit evidence, rerun without the inventory flag and
check one matching decision per change in the PR. Repeat after any new change.

```powershell
$base = git rev-parse origin/main
pwsh -NoProfile -File scripts/validate-documentation-impact.ps1 -Base $base -Head (git rev-parse HEAD) -Inventory
```

```bash
bash scripts/validate-documentation-impact.sh --base "$(git rev-parse origin/main)" --head "$(git rev-parse HEAD)" --inventory
```

**DE** Bei mehreren Änderungen bekommt jeder Eintrag eine eigene Liste
`changedPaths`. Zusammen müssen sie alle geänderten Pfade abdecken.
Die Prüfsumme bindet Pfade und Inhalte vor und nach der Änderung ab dem
gemeinsamen Git-Vorfahren. Der Nachweis selbst ist ausgenommen. Der Check
`Documentation Impact` prüft auch nach einer Änderung am PR-Text erneut.
Er liest Git-Objekte und prüft relative Markdown-Dateilinks. Für konkrete
Beispiele kann jeder Eintrag zusätzlich `exampleChecks` enthalten, etwa
wie unten. Die Prüfung vergleicht Text und Dateipfad. Führe echte
Beispielaufrufe getrennt aus und dokumentiere Plattform und Ergebnis.
Die fachliche Bewertung bleibt Aufgabe des Reviews.

**EN** For multiple changes, use per-entry path lists covering the entire
diff. The digest covers names and before/after content since the merge base,
excluding the record itself. PR edits also trigger validation. The check
reads Git objects and verifies relative Markdown file links. Optional
`exampleChecks` verify literal text and the referenced file relative to the
declared working directory. Run examples separately, record platform and
result, and review the meaning of the text.

```json
{
  "exampleChecks": [{
    "document": "docs/documentation-governance.md",
    "contains": ["-Inventory", "--inventory"],
    "workingDirectory": ".",
    "file": "scripts/validate-documentation-impact.ps1"
  }]
}
```

**DE** Alte Nachweise 1.0 und 1.1 bleiben über den Dateimodus lesbar.
Für reine Aktualisierungen bestehender Sperrdateien durch Dependabot und
für das Paar aus Changelog und Release-Manifest durch den Release-Please-Bot
dokumentiert die CI die Entscheidung direkt im Prüflog. Ein alter Nachweis
gilt dabei nie für den neuen Diff. Die Statistik lässt die Nachweisdatei
aus, um einen Zirkelschluss zwischen Bericht und Prüfsumme zu vermeiden.

**EN** File mode still reads historical 1.0 and 1.1 records. CI records
decisions directly for Dependabot updates limited to existing lockfiles and
for the Release Please bot updating only the changelog and release manifest
together. Old evidence never covers a new diff. Statistics exclude the
evidence file to avoid a cycle between the report and its digest.

## Portable Testdaten / Portable Test Data

Die positiven und negativen Vertragsbeispiele liegen unter
`scripts/tests/documentation-impact/fixtures/`. Dieser Pfad ist Bestandteil
des kanonischen Wartungspakets. Dadurch bleiben die kopierten Test-Runner in
Level-1-/Level-2-Repositories ausfuehrbar und haengen nicht von einem
historischen Feature-Verzeichnis der Level-0-Quelle ab.

*Positive and negative contract fixtures live under
`scripts/tests/documentation-impact/fixtures/`. The canonical maintenance
package includes this path, so copied test runners remain executable without
depending on a historical Level-0 feature directory.*

<!-- BEGIN spec-kit-diagrams-completion -->
## Diagramme und Ergebnisberichte / Diagrams and outcome reports

[Mermaid- und Abschlussbericht-Regeln](spec-kit-diagrams-and-completion-reports.md)
führen vom neuen Lastenheft zum belegten Feature-Ergebnisbericht. / The linked
rules explain accessible intake diagrams and evidence-based feature reports.
<!-- END spec-kit-diagrams-completion -->

## Serien und Ausgaben / Series and outputs

DE: Jede betroffene Datei hat genau eine Entscheidung in `affectedDocuments`.
`reviewedDocuments` benennt auch nur gelesene Verweise. Bei einer geänderten
Erzeugungsquelle wähle `UpdateRequired`. Nur das Ergebnis erhält `GeneratedUpdate`
mit `generatedSource.path`, Renderer und Ausgabehash. Prüfe relative Zielpfade,
Git-Sichtbarkeit und praktische Beispiele erneut am gerenderten Stand.
Prüfe vor jeder Übergabe kumulativ und erhalte alte Nachweise bei Nachprüfungen.

EN: Assign one decision per affected file in `affectedDocuments`.
`reviewedDocuments` also includes read-only references. Use `UpdateRequired`
for an edited source. Only its output gets `GeneratedUpdate` with
`generatedSource.path`, renderer and output hash. Recheck relative targets,
Git visibility and practical examples after rendering. Review cumulative
changes before each handoff and preserve previous evidence during rechecks.
