# Leere Berichtsvorlage: Preset-Praxistest / Blank report: preset end-to-end test

Diese Vorlage bleibt leer, bis ein Maintainer einen konkreten Lauf beauftragt. Der ausgefüllte Bericht wird **außerhalb des Test-HOME** gespeichert. Vor öffentlicher Veröffentlichung werden Personen-, Geräte- und lokale Pfadangaben sowie Logs geprüft und bereinigt. Vor den Restarbeiten auf die [persönliche Abnahme](acceptance.md) warten. Aufbewahrung gesondert festlegen.

Keep this template blank until a maintainer requests an exact run. Save the completed report **outside the test HOME**. Before public release, review and remove personal, device and local-path details and unsafe log content. Wait for [personal acceptance](acceptance.md#english) before closeout. Agree on retention separately.

<a id="status-de"></a>

## Fortschritt auf einen Blick

**_Kurzfazit · Datum · Uhrzeit und Zeitzone_**

_Letzter bestätigter Schritt, Änderung seit dem letzten Bericht und nächster Schritt._

Schreibe zuerst Deutsch, dann Englisch auf Sprachniveau B2 (GER/CEFR).
Erkläre Fachwörter beim ersten Gebrauch. Die Berichte richten sich ab dem
ersten Ausbildungsjahr an alle vier IT-Berufe der IHK.

- Fachinformatikerinnen und Fachinformatiker aller vier Fachrichtungen
  (Anwendungsentwicklung, Systemintegration, Daten- und Prozessanalyse,
  Digitale Vernetzung)
- IT-System-Elektronikerinnen und IT-System-Elektroniker
- Kaufleute für IT-System-Management
- Kaufleute für Digitalisierungsmanagement

**Vorlage für den Status.** Eine Übergabe bestätigt, dass ein Schritt die
vorgeschriebenen Prüfungen bestanden hat. Trenne erledigte Aufgaben, Vorprüfung,
Übergabe und persönliche Abnahme. Zeige bei seriellen Läufen je Feature
(Funktion oder Arbeitspaket) eine Zeile in Reihenfolge. Zeige bei parallelen
Läufen je Serie eine Zeile und je Feature eine Spalte. Nenne Phase, Aufgaben
(erledigt/gesamt), Status in Worten, belegte und maximale Plätze sowie die
Warteschlange. Erkläre Probleme, Korrektur, Gegenprobe und offene Bestätigung.
Trenne Freigabe, tatsächlichen Start, Stoppwunsch und Halt. Verlinke Nachweise
und markiere ältere oder fehlende Angaben.

**Übersichtsgrafik.** Ersetze alle Beispielwerte durch aktuelle Zahlen.
Zeige je Serie und insgesamt die bestätigten Übergaben im Verhältnis zu
allen geplanten Features. Bei einem seriellen Lauf genügt ein Gesamtbalken.
Zähle jedes Feature einmal. Berechne die Gesamtquote aus den Summen. Runde
nur die Balkenlänge auf 20 Felder. Ein volles Feld entspricht 5 Prozentpunkten.
Bei unbekanntem Umfang schreibe „offen“ und lasse den Balken weg.

**Textbeispiel.** C# und Python erreichen je 4 von 5 (80 %), Java, Rust und Go
je 3 von 5 (60 %), Swift 1 von 5 (20 %). Insgesamt sind 18 von 30 bestätigt (60 %).

<details>
<summary>Beispielgrafik anzeigen oder überspringen</summary>

```text
C#      ████████████████░░░░  80 %  4/5
Java    ████████████░░░░░░░░  60 %  3/5
Rust    ████████████░░░░░░░░  60 %  3/5
Go      ████████████░░░░░░░░  60 %  3/5
Python  ████████████████░░░░  80 %  4/5
Swift   ████░░░░░░░░░░░░░░░░  20 %  1/5

Gesamt  ████████████░░░░░░░░  60 %  18/30
```

</details>

**Barrierefreiheit.** Prüfe die anwendbaren Kriterien der
[WCAG 2.2, Stufe AA](https://www.w3.org/TR/WCAG22/). Gib allen Balken
gleichwertige Textwerte und nutze beschriftete Tabellen. Vermeide Ansagen
einzelner Blockzeichen. Blende rein dekorative Balken im Web für Hilfsmittel
aus und markiere sie im PDF als Artefakte. Kennzeichne den Sprachwechsel.
Prüfe Kontrast, schmale Ansicht, Vergrößerung, Tastatur, Fokus, Lesereihenfolge,
Screenreader und Braille. Halte Ergebnisse und Prüflücken getrennt fest.

## Deutsch: Auftrag und Quellenstand

| Feld | Eintrag |
|---|---|
| Run-ID, Szenario, Start und Abschluss | _auszufüllen_ |
| Maintainer und Startfreigabe | _auszufüllen_ |
| Host oder Sandbox; OS, Architektur, Image falls benutzt | _auszufüllen_ |
| Level-0-Commit und Hash der gewählten Matrix | _auszufüllen_ |
| Modell-/Runner-Profil und Vorprüfung | _auszufüllen_ |
| Shell, Version und tatsächliche Aufrufe | _auszufüllen; [Beispiele](shell-examples.md) sind kein Ausführungsnachweis_ |
| Laufzeitgrenze, Abbruchregel, tatsächliche Dauer | _auszufüllen_ |
| Isoliertes Test-HOME und Hash der echten Home-Dateien vorher/nachher | _nur geschützte Fassung: Pfad; öffentlich: abstrakter Nachweis_ |
| DeliveryMode und Remote-Prüfung | `LocalImplementation`; _keine Remotes belegen_ |
| Verwendete synthetische Testdaten | _auszufüllen_ |

## Deutsch: Level-1/2-Aufbau

| Ebene | Sprache | Commit oder Stand | 15/16 Presets · Versionen und Hashes | Ergebnis |
|---|---|---|---|---|
| Level 1 – genau ein Repo | Koordination | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ |
| Level 2 – eine Zeile je Sprache | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ |

## Deutsch: Features und Tests

Für **jede Sprache** und jede Position (A/B 1–5, C/D 1–4) eine eigene Zeile anlegen. Bei uncommittierter Arbeit Basiscommit und Hash-Inventar des geprüften lokalen Stands angeben. Befehle, aktuelle Zahlen, Fehler und Skips stammen aus diesem Lauf. Frühere Tests ausdrücklich als historisch markieren, statt sie mitzuzählen. Runner-Selbsttests, Produktfälle und unabhängige Abnahme getrennt ausweisen.

| Sprache | Position und Lastenheft | Commit oder geprüfter lokaler Stand | Testbefehl und Anzahl | Bestanden / Fehlgeschlagen / Blockiert | Wichtiger Belegauszug und Hash |
|---|---|---|---|---|---|
| _auszufüllen_ | 1 – Anwendung | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ |
| _auszufüllen_ | 2 – Tests | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ |
| _auszufüllen_ | 3 – A/B Dialog, C/D Weboberfläche | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ |
| _auszufüllen_ | 4 – A/B TUI, C/D Handbuch | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ |
| _auszufüllen_ | 5 – Handbuch (nur A/B) | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ |

## Laufstatistik / Feature run counts

Einmal pro Gesamtbericht ausfüllen. Je Feature den Beleg mit SHA-256 oben
angeben. Bei Kampagnen dort auch das Worker-Ergebnis mit `Kampagne/Worker`
nennen. Nach Prüfung die folgende Zeile durch den [Prüfvermerk](../../spec-kit-runs/README.md#field-runs)
ersetzen und eine Zeile je gestartetem Feature eintragen. Platzhalter entfernen.

Complete once per report. Cite the feature proof and its SHA-256 above. For
campaigns also identify the worker result as `campaign/worker` there. After
review replace the next marker with the [review record](../../spec-kit-runs/README.md#field-runs)
and enter one row per started feature. Remove placeholders.

FIELD-REVIEW pending

| Typ / Type | Lauf / Run | Serie / Series | Feature | Stand / Stage | Modus / Mode | Kampagne/Worker oder / or - | SHA-256 |
|---|---|---|---|---|---|---|---|
| FIELD | _run_ | _series_ | _feature_ | _stage_ | _mode_ | - | _hash_ |

## Deutsch: Preset-Abdeckung

Die vollständige [Abdeckungsmatrix](preset-coverage-template.md#preset-evidence-fields)
mit Laufkontext und allen 15 oder 16 Zeilen je Level-2-Sprachpfad hier einfügen.
Gemeinsame Level-1-Kampagnenbelege einmal aufnehmen und je betroffenem
Sprachpfad über ihre Beleg-ID referenzieren. Versions- und Funktionsnachweise
im Bericht zusammenfassen oder dauerhaft erreichbar referenzieren, damit sie
nach der Bereinigung des Test-HOME verständlich bleiben. Getrennte Nachweise
für Negativ-Gates ergänzen und offene oder blockierte Zeilen ausweisen.
Status und belegte Versionsbeziehung für Katalogeinreichungen aus dem
[Runbook](README.md#community-submission-evidence) ableiten.

Je Preset für README und Einreichung festhalten, welche Belege öffentlich
freigegeben sind. Fehlende Angaben als offen kennzeichnen.

| Praktischer Einsatz | Feldtest | Kontinuierliche Verbesserung | Aussagegrenzen |
|---|---|---|---|
| Projekt, Version, Register- oder Laufbeleg | Szenario, System, Modus, Version und Bezug zur Einreichung, Abschnitt am festen Commit | Beobachtung, Änderung oder geplante Gegenprobe, Stand und Quelle | Status und offene Prüfungen |

## Deutsch: Menschliche Prüfung und A11Y

| Prüfpunkt | Tatsächliche Beobachtung, Hilfsmittel und Grenze |
|---|---|
| Persönliche Lernprüfung: Status, Rolle, selbst geprüfte Schritte und Abweichungen | _ausstehend oder mit Beobachtung und Beleg ausgefüllt_ |
| A/B je Sprache, Feature 4 | _Framework und Version, Terminal, Fenstergrößen, Fokus, Korrektur, Wiederherstellung_ |
| A/B nur C#, Feature 4 | _Quellstelle der Terminal.Gui-Steuerelemente, Fokusfolge in beide Richtungen, Auswahl und Berechnen per Schaltfläche_ |
| CLI/Dialog/TUI oder HTTP/Web: Tastatur, Text und Fehler | _auszufüllen_ |
| Screenreader, Braille und ggf. Textbrowser | _jeweils getrennt ausfüllen oder begründet nicht geprüft_ |
| [Startort](shell-examples.md#host-check) und Lernhilfen | _Rechner und Ordner je Umgebung geprüft, Wechsel und Rückweg, private Daten geschützt, Grafik und gleichwertige Erklärung oder Grund für reine Textanleitung_ |
| Start aus dem übergebenen Paket, beide Sprachen | _PDF-Prüfsumme, pwsh zuerst, je Shell Version, Start- und Zielordner, Dateiprüfung, Soll und Ist, Beenden_ |
| [HTTP-01 (C/D)](shell-examples.md#service-check) je Sprachpfad | _Host-Port, Ziel, Status, Seitenmerkmal und Paket. Schnellstart und PDF je Shell prüfen. Wiederverwendung, einmaliger Start mit Gegenprüfung und Konflikt getrennt belegen. Wer hat gestartet und beendet? Offene Prüfungen nennen._ |
| TUI-01 (A/B) je Umsetzung und Terminal | _Tastenhinweise und tatsächliche Wirkung, Fokus, breite und schmale Ansicht, Fehler, Größenwechsel und Beenden. Soll, Ist und Beleg._ |
| [B2 · SwiftTUI 004](tui-frameworks.md#swift-b2-de) | _Je eine Zeile für Testumgebung, semantische Lesereihenfolge, echtes Terminal, Lesemodus, VoiceOver und Braille. Jeweils Version, Aufgabe, Soll, Ist, Beleg oder Grund der Prüflücke._ |
| PDF-01 (A–D) je Sprachfassung und Bedienweg | _PDF-Seite, Paketstand, Eingaben oder Tastenfolge, Erfolg, Fehler ohne altes Ergebnis, Korrektur und Beenden. Soll, Ist, Beleg und offene Schritte._ |
| [WebCalc C3](scenario-c-webcalc.md) | _Gestaltung, schmale Ansicht, Fokus und Ansagen. Falls WAVE genutzt wurde, Browser, Versionen, Fehler, Kontrastfehler, Warnungen und AIM Score je geprüftem Zustand (Start, Ergebnis, Fehler, Korrektur) angeben._ |
| [PS-01](shell-examples.md#ps-01) (A–D) je Sprache und Plattform | _Geprüfte Beispiele, Cmdlet-Namen und Befehlstypen, Test aus Schnellstart und PDF, Abweichungen und Nachprüfung_ |
| Web-API (C/D) aus dem PDF | _pwsh mit `Invoke-WebRequest` und Bash mit curl, lokale Portwahl, Erfolg, Fehler und Korrektur mit HTTP-Status und Inhalt je Sprache_ |
| [PDF-01 · Lernteil](../../programming-handbooks.md) | _Je Programmiersprache und je System (macOS, Windows, Linux/Ubuntu) getrennt eintragen. Übungsstand, Sprachfassung, Shell, VS Code und Vim, erster Lauf, Änderung, Soll/Ist, Haltepunkt, Textausgabe, Gegenprobe, Rückkehr und Lösungen. Fehlende native Tests mit Grund offen lassen._ |
| [PDF-01 · Navigation](../../documentation-style.md#navigation-im-pdf) | _Sprachwahl oben je Seite, Inhaltsverzeichnis ab Seite 1, Seitenzahlen und Rücksprünge. Geprüfte Ziele, PDF-Prüfsumme, Tastaturtest und offene Punkte._ |
| [PDF-01 · Satz](shell-examples.md#pdf-example) | _Vorlagenstand, New Computer Modern für Text und Überschriften, DejaVu Sans Mono ohne Ligaturen für Befehle, Code und Tasten. Einbettung beider Schriften und Kopiertest je Sprachfassung belegen._ |
| PDF: Quelle, Hash, eingebettete Schriften, Umbrüche, Struktur, Sprache, Reihenfolge, Links, Textalternativen | _automatische Strukturprüfung, Sichtprüfung und praktische Tastaturprüfung getrennt zur selben PDF-Fassung_ |
| Nicht geprüfte WCAG-2.2-AA-Kriterien und Grund | _auszufüllen_ |

## Deutsch: Verbesserungen für den nächsten Lauf

Gib je Beobachtung das [Ziel der Verbesserung](README.md#aus-dem-lauf-lernen) an. Nenne das zuständige Preset für projektübergreifende Regeln und den Runbook-Abschnitt oder die Vorlage für feldtestspezifische Details.

Übernimm beim Szenarioabschluss die [Rückblicke aller Sprachpfade](README.md#aus-dem-lauf-lernen), fasse doppelte Beobachtungen zusammen und behalte blockierte Pflichtnachweise im Ergebnis sichtbar. Frühere Logpfade sind optional; der gekürzte, bereinigte Belegauszug muss ohne Test-HOME verständlich sein. Eine Zeile pro relevanter Beobachtung, sonst „keine neue Beobachtung“. Persönliche Rückmeldungen als solche kennzeichnen; ausstehende Prüfung nicht als Ergebnis ausgeben.

| ID, Feature, Sprache | Problem und Belegauszug, Quellpfad/Hash soweit vorhanden | Übertragbare Regel und nicht übertragbares Detail | Szenario/Plattform und Entscheidung | Verantwortlich, Auslöser und nächste Gegenprobe |
|---|---|---|---|---|
| _auszufüllen_ | _auszufüllen_ | _auszufüllen_ | _z. B. Promote oder ObserveAgain_ | _auszufüllen_ |

**Für den nächsten Auftrag:** _nur belegte Regel-IDs und ihren Geltungsbereich oder keine Übernahme_. Effizienz erst nach zwei unabhängigen Feldbeobachtungen bewerten. Git-Zeit oder Git-Volumen ist keine gemessene Arbeitszeit. Keine Freigabe für einen neuen Lauf oder eine Änderung zentraler Regeln.

## Deutsch: Bewertung und Bereinigung

**Nachgewiesen:** _auszufüllen_

**Fehlgeschlagen, blockiert oder nicht anwendbar:** _auszufüllen und begründen_

**Vergleich mit anderem Ausführungsort:** _separate Run-ID und Unterschiede angeben oder N/A_

**Nächste vorgeschlagene Aktion:** _auszufüllen; keine automatische Autorisierung_

**Persönliche Abnahme vor Restarbeiten** · _Ausstehend / Änderungen gewünscht / abgenommen. Person, Datum, Szenarien, Sprachen, Fassung, Prüfsummen und Rückmeldung._

**Bereinigung** · _Ohne eigenen Auftrag alles aufbewahren. Auftrag, Datum, Person, Zielpfade, aufbewahrte Dateien, Berichtskontrolle und Home-/Registry-Prüfsummen vor und nach dem Aufräumen eintragen._

**Abschluss** · _Absoluter Berichtspfad, tatsächlich entfernte Ressourcen und Grenzen der Nachprüfung. Bei reiner Berichtsablage entfallene Links ersetzen und auf den erforderlichen neuen Lauf hinweisen._

---

<a id="status-en"></a>

## Progress at a glance

**_Summary · date · time and time zone_**

_Last confirmed step, change since the previous report and next step._

Write in German first, then English at CEFR B2 level. Explain terms when they
first appear. Include first-year apprentices in all four IHK IT occupations.

- IT specialists in application development, systems integration, data and
  process analysis, or digital networking
- IT systems electronics technicians
- IT systems management assistants
- Digitalisation management assistants

**Status template.** A handoff confirms that a step passed the required checks.
Distinguish completed tasks, preflight checks, handoff and personal acceptance.
For serial runs, use one row per feature (a function or work package) in order.
For parallel runs, use one row per series and one column per feature. Include
phase, tasks (done/total), status in words, occupied and maximum slots, and
queue order. Explain problems, fixes, rechecks and pending confirmation.
Distinguish approval, actual start, stop request and pause. Link evidence
and flag stale or missing information.

**Overview chart.** Replace all sample values with current figures. Show
confirmed handoffs out of planned features per series and overall. A single
total bar is enough for serial runs. Count each feature once. Divide the
combined counts for the overall percentage. Round only the bar length to
20 cells. Each filled cell represents 5 percentage points. If the total
is unknown, write “unknown” and omit the bar.

**Text example.** C# and Python each have 4 of 5 (80%), Java, Rust and Go
each have 3 of 5 (60%), and Swift has 1 of 5 (20%). Overall, 18 of 30
features are confirmed (60%).

<details>
<summary>Show or skip the example chart</summary>

```text
C#      ████████████████░░░░  80 %  4/5
Java    ████████████░░░░░░░░  60 %  3/5
Rust    ████████████░░░░░░░░  60 %  3/5
Go      ████████████░░░░░░░░  60 %  3/5
Python  ████████████████░░░░  80 %  4/5
Swift   ████░░░░░░░░░░░░░░░░  20 %  1/5

Total   ████████████░░░░░░░░  60 %  18/30
```

</details>

**Accessibility.** Check applicable [WCAG 2.2 Level AA](https://www.w3.org/TR/WCAG22/)
criteria. Give each bar an equivalent text value. Label table headers.
Avoid reading individual block characters aloud. Hide decorative bars from
assistive technology on the web and mark them as artifacts in PDFs. Identify
language changes. Check contrast, narrow views, zoom, keyboard use, focus,
reading order, screen readers and braille. Record test results and gaps separately.

## English: request and source state

| Field | Entry |
|---|---|
| Run ID, scenario, start and finish | _to fill_ |
| Maintainer and start approval | _to fill_ |
| Host or Sandbox; OS, architecture, image if used | _to fill_ |
| Level 0 commit and chosen matrix hash | _to fill_ |
| Model/runner profile and preflight | _to fill_ |
| Shell, version and actual invocations | _to fill; [examples](shell-examples.md#english) are not evidence of execution_ |
| Time limit, stop rule, actual duration | _to fill_ |
| Isolated test HOME and real home-file hashes before/after | _protected copy: path; public copy: abstract evidence_ |
| Delivery mode and remote check | `LocalImplementation`; _prove no remotes_ |
| Synthetic test data used | _to fill_ |

## English: Level 1/2 layout

| Level | Language | Commit or state | 15/16 presets · versions and hashes | Result |
|---|---|---|---|---|
| Level 1 – exactly one repository | Coordination | _to fill_ | _to fill_ | _to fill_ |
| Level 2 – one row per language | _to fill_ | _to fill_ | _to fill_ | _to fill_ |

## English: features and tests

Add a separate row for **every language** and each position (A/B 1–5, C/D 1–4). For uncommitted work, state the base commit and hash inventory of the verified local state. Commands, current counts, errors and skips come from this run. Mark earlier tests as historical rather than counting them again. Distinguish runner self-tests, product cases and independent acceptance.

| Language | Position and intake | Commit or verified local state | Test command and count | Passed / Failed / Blocked | Key evidence excerpt and hash |
|---|---|---|---|---|---|
| _to fill_ | 1 – application | _to fill_ | _to fill_ | _to fill_ | _to fill_ |
| _to fill_ | 2 – tests | _to fill_ | _to fill_ | _to fill_ | _to fill_ |
| _to fill_ | 3 – A/B dialogue, C/D web UI | _to fill_ | _to fill_ | _to fill_ | _to fill_ |
| _to fill_ | 4 – A/B TUI, C/D handbook | _to fill_ | _to fill_ | _to fill_ | _to fill_ |
| _to fill_ | 5 – handbook (A/B only) | _to fill_ | _to fill_ | _to fill_ | _to fill_ |

## English: preset coverage

Insert the complete [coverage matrix](preset-coverage-template.md#preset-evidence-fields)
with its run context and all 15 or 16 rows for each Level 2 language track. Include
shared Level 1 campaign evidence once and cite its evidence ID from each
affected track. Summarize version and functional evidence in the report or link
to a durable copy so it remains understandable after cleanup of the test HOME.
Record separate evidence for negative gates and identify open or blocked rows.
For catalog submissions, derive the status and any evidenced version relation
using the [runbook](README.md#community-submission-evidence).

For each preset, record which evidence is approved for the public README
and submission. Mark missing information as open.

| Practical use | Field testing | Continuous improvement | Evidence boundaries |
|---|---|---|---|
| Project, version, registry or run record | Scenario, platform, mode, version and relation to submission, section at fixed commit | Observation, change or planned check, status and source | Coverage status and remaining checks |

## English: human review and accessibility

| Check | Observed result, assistive tools and limit |
|---|---|
| Personal learner review: status, role, steps personally reviewed and differences | _pending or completed with observations and evidence_ |
| A/B per language, feature 4 | _framework and version, terminal, sizes, focus, recovery and restoration_ |
| A/B C# only, feature 4 | _source location of Terminal.Gui controls, focus order in both directions, selection and calculation using the button_ |
| CLI/dialogue/TUI or HTTP/web: keyboard, text and errors | _to fill_ |
| Screen reader, Braille and text browser where applicable | _record separately, or give a reason for not testing each_ |
| [Starting environment](shell-examples.md#host-check) and learning aids | _Computer and folder checked per environment, transitions and return path, private data protected, diagram with equivalent explanation or reason for text only_ |
| Launch from the delivered package in both languages | _PDF digest, pwsh first, each shell version, initial and target folders, file check, expected and actual output, exit_ |
| [WebCalc C3](scenario-c-webcalc.md) | _Design, narrow layout, focus and announcements. If using WAVE, record browser, versions, errors, contrast errors, alerts and AIM Score for each tested state (initial, success, error, correction)._ |
| [HTTP-01 (C/D)](shell-examples.md#service-check) per language track | _Host port, target, status, page marker and package. Check quick start and PDF in each shell. Record reuse, single startup with recheck and conflict separately. Who started and stopped the service? Identify pending checks._ |
| TUI-01 (A/B) per implementation and terminal | _Key hints and actual actions, focus, wide and narrow views, error, resize and exit. Expected and observed results with evidence._ |
| [B2 · SwiftTUI 004](tui-frameworks.md#swift-b2-en) | _One row each for harness, semantic reading order, real terminal, reader mode, VoiceOver and Braille. Include version, task, expected and actual outcome, evidence or reason for missing coverage._ |
| PDF-01 (A–D) per language edition and interface | _PDF page, package revision, inputs or keys, success, error with no stale result, correction and exit. Expected and observed results, evidence and pending steps._ |
| [PS-01](shell-examples.md#ps-01) (A–D) per language and platform | _Examples checked, cmdlet names and command types, quick start and PDF tests, differences and retest_ |
| Web API (C/D) from the PDF | _pwsh with `Invoke-WebRequest` and Bash with curl, local port selection, success, error and correction with HTTP status and body per language_ |
| [PDF-01 · Practice](../../programming-handbooks.md#english) | _Record separately per programming language and system (macOS, Windows, Linux/Ubuntu). Practice revision, language edition, shell, VS Code and Vim, initial run, change, expected/actual values, breakpoint, text output, second check, restoration and answers. Mark missing native checks pending with the reason._ |
| [PDF-01 · Navigation](../../documentation-style.md#pdf-navigation) | _Top language links per page, contents starting on page 1, page numbers and return links. Record checked destinations, PDF hash, keyboard test and gaps._ |
| [PDF-01 · Typesetting](shell-examples.md#pdf-example) | _Style revision, New Computer Modern for text and headings, DejaVu Sans Mono without ligatures for commands, code and keys. Record embedding of both fonts and copy tests in each language._ |
| PDF: source, hash, embedded fonts, line breaks, structure, language, order, links, alternatives | _separate automated structure, visual and practical keyboard checks against the same PDF version_ |
| Untested WCAG 2.2 AA criteria and reason | _to fill_ |

## English: improvements for the next run

Record [where each improvement belongs](README.md#learn-from-each-run). Name the relevant preset for rules that apply across projects and the runbook section or template for field test details.

At scenario closeout, combine [the retrospectives from all language tracks](README.md#learn-from-each-run), merge duplicate observations and keep blocked required evidence visible. Old log paths are optional; the short, sanitized excerpt must make sense without the test HOME. Add one row per relevant observation, or write “no new observation.” Label personal feedback as such and never report a pending review as a result.

| ID, feature, language | Problem and evidence excerpt, source path/hash if available | Reusable rule and nonportable detail | Scenario/platform and decision | Owner, trigger and next check |
|---|---|---|---|---|
| _to fill_ | _to fill_ | _to fill_ | _e.g. Promote or ObserveAgain_ | _to fill_ |

**For the next request:** _only evidenced rule IDs and their scope, or none_. Assess efficiency only after two independent field observations. Git time or volume is not measured active work. No authority to start a new run or change central rules.

## English: assessment and cleanup

**Proved:** _to fill_

**Failed, blocked or not applicable:** _to fill with reasons_

**Comparison with another execution location:** _give separate run ID and differences or N/A_

**Proposed next action:** _to fill; no automatic authority_

**Personal acceptance before closeout** · _Pending / changes requested / accepted. Reviewer, date, scenarios, languages, edition, digests and feedback._

**Cleanup** · _Keep everything without a separate request. Record request, date, requester, target paths, retained files, report check and home/registry digests before and after cleanup._

**Closeout** · _Absolute report path, actual removals and limits on rechecking. For report-only retention, replace obsolete links and explain the need for a fresh run._

## Versuche und Übergaben / Attempts and handoffs

Je Versuch eine Zeile. Trenne geplante Prüfhalte, echte Fehler, Wartezeiten und
aktive Zeit. Summiere parallele Zeiträume für die Wandzeit nur einmal. Stelle
Git-Stand und uncommittierte Arbeit getrennt dar. Erhalte Original und Nachprüfung.

One row per attempt. Separate planned gates, failures, waiting and active time.
Count overlapping intervals once for wall time. Report Git state and uncommitted
work separately. Preserve the original and the recheck.

| Serie, Worker, Schritt, Versuch / Series, worker, step, attempt | Status, Grund / State, cause | Start, Ende, aktiv, Warten / Start, end, active, wait | Basis und Diff-Hash / Base and diff digest | Nachweis, Ablauf, Vorgänger / Evidence, expiry, predecessor |
|---|---|---|---|---|
| — | — | — | — | — |
