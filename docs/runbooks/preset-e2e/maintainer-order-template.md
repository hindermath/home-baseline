# Leere Auftragsvorlage: Preset-Praxistest / Blank request: preset end-to-end test

Diese Vorlage ist **kein erteilter Auftrag**. Vor einem Lauf alle Pflichtfelder ausfüllen, die aktuelle Repository-Guidance prüfen und den konkreten Start gesondert beauftragen. Für A, B, C und D jeweils einen eigenen Auftrag verwenden.

This template is **not an approved request**. Fill all required fields, check current repository guidance and separately authorize the exact start. Use a separate request for A, B, C and D.

| Pflichtfeld / Required field | Wert / Value |
|---|---|
| Verantwortlicher Maintainer / Responsible maintainer | _auszufüllen / to fill_ |
| Szenario A, B, C oder D / Scenario A, B, C or D | _auszufüllen / to fill_ |
| Neue Run-ID und neues Test-HOME / New run ID and test HOME | _auszufüllen / to fill_ |
| Ausführungsort Host oder Sandbox / Execution location Host or Sandbox | _auszufüllen / to fill_ |
| [Rechnerprüfung / Computer check](shell-examples.md#host-check) | _Privat je Umgebung Name, Paketpfad und Shell festhalten. Öffentliche Beispiele anonymisieren. / Privately record name, package path and shell for each environment. Anonymise public examples._ |
| Host-Plattform, Version, Architektur / Host platform, version, architecture | _auszufüllen / to fill_ |
| Sprache bei A oder C / Language for A or C | _auszufüllen oder B/D: alle sechs / to fill or B/D: all six_ |
| Serie je Sprache / Series per language | A/B 1–5 · C/D 1–4 |
| A/B [TUI-Framework](tui-frameworks.md) | _je Sprache Paket, Version, Quelle, Lizenz, Zielterminal und Prüfnachweis / per language package, version, source, licence, target terminal and evidence. C# · Terminal.Gui v2. C/D · N/A_ |
| B2 · SwiftTUI 004 | _[Prüfwege](tui-frameworks.md#swift-b2-de), Testziel, Terminal, Lesemodus, verfügbare Hilfsmittel und Nachweispfade vorab festlegen. / Plan [checks](tui-frameworks.md#swift-b2-en), test target, terminal, reader mode, available assistive technology and evidence paths in advance._ |
| Level-0-Revision und Preset-Matrix-Hash / Level 0 commit and preset matrix hash | _auszufüllen / to fill_ |
| Ablage des Installationsnachweises / Location for installation evidence | _außerhalb des Test-HOME, A/C je Lauf, B/D je Sprachpfad plus gemeinsamer Level-1-Beleg / outside the test HOME, per run for A/C, per track plus shared Level 1 evidence for B/D. [Abdeckungsmatrix / Coverage matrix](preset-coverage-template.md#preset-evidence-fields)_ |
| Profil, Paketstände, Prüfsummen / Profile, packages, digests | _ausfüllen / fill in_ |
| Schreibpfade, lokale Korrekturen und Commitrechte / Write scope, local fixes and commit authority | _ausfüllen / fill in_ |
| Empfänger, Modelle, erlaubte Datenarten und Übertragungen / Recipients, models, permitted data and transfers | _ausfüllen / fill in_ |
| Unabhängige Prüfung, Quellen, technische Entscheidungsrechte, Nachprüfung / Independent review, sources, technical authority, recheck | _ausfüllen / fill in_ |
| Budget, Zeitgrenze, Wiederholungen und Stoppzeit mit Zeitzone / Budget, deadline, retries and stop time with zone | _ausfüllen / fill in_ |
| Dauerhafter Arbeitsbereich, Sicherung und Wiederanlaufprobe / Durable workspace, backup and recovery rehearsal | _ausfüllen / fill in_ |
| Grenze der persönlichen Abnahme, getrennte Bereinigung / Personal acceptance boundary, separate cleanup | _ausfüllen / fill in_ |
| Geprüftes Modell-/Runner-Profil / Checked model/runner profile | _auszufüllen / to fill_ |
| Shell und Version / Shell and version | _PowerShell 7 mit [Cmdlets](shell-examples.md#ps-01), zusätzlich Bash auf macOS/Linux; [Beispiele](shell-examples.md) / PowerShell 7 with [cmdlets](shell-examples.md#ps-01), also Bash on macOS/Linux; [examples](shell-examples.md#english)_ |
| Laufzeitgrenze und Abbruchregel / Time limit and stop rule | _auszufüllen / to fill_ |
| Maximal gleichzeitige Worker / Maximum concurrent workers | _A/C: 1; B/D: höchstens 3 / A/C: 1; B/D: at most 3_ |
| Festgelegter DeliveryMode / Fixed delivery mode | `LocalImplementation` |
| Erlaubte Testdaten und lokale Ports / Allowed test data and local ports | _auszufüllen / to fill_ |
| [Berichtsablage / Report location](acceptance.md) | _Host-Dokumente, absoluter Laufpfad außerhalb des Test-HOME und Sync-Status / host Documents, absolute run path outside test HOME and sync status_ |
| [Laufstatistik / Run counts](../../spec-kit-runs/README.md#field-runs) | _zentrales Berichtsarchiv, verantwortliche Person, stabile Serien-ID je Sprache / central report archive, reviewer, stable series ID per language_ |
| [HTTP-01 (C/D)](shell-examples.md#service-check) | _Je Sprachpfad Adresse und Paket zuordnen. Wiederverwendung, einmaligen Start und Konflikt getrennt prüfen. / Assign an address and package per track. Test reuse, single startup and conflict separately._ |
| [PDF-01 · Lernteil / Practice](../../programming-handbooks.md) | _Übungskopie und Aufgaben je Programmiersprache, VS Code und Vim, Fehlersuche, Lösungen, geplante native Prüfungen auf macOS, Windows und Linux/Ubuntu. / Practice copy and tasks per programming language, VS Code and Vim, debugging, answers and planned native checks on macOS, Windows and Linux/Ubuntu._ |
| [PDF-01 · Navigation](../../documentation-style.md#navigation-im-pdf) | _Sprachwahl oben auf jeder Seite, verlinktes Inhaltsverzeichnis auf Seite 1, Rücksprung und Tastaturprüfung einplanen. / Plan top language links on every page, linked contents on page 1, return links and keyboard checks._ |
| [PDF-01 · Satz / Typesetting](shell-examples.md#pdf-example) | _New Computer Modern und DejaVu Sans Mono im Zielsystem prüfen. Satzvorlage und Version im Projekt festhalten. / Verify New Computer Modern and DejaVu Sans Mono on the target system. Record the style template and revision in the project._ |
| [Pflicht für künftige Feldtests](README.md#pflicht-für-künftige-feldtests) / [Required for future field tests](README.md#required-for-future-field-tests) | _Je Sprachpfad und Plattform PS-01 und PDF-01 (A–D) sowie TUI-01 (A/B) und HTTP-01 (C/D) mit Lastenheft, Zielumgebung und Prüfschritten einplanen. / Plan PS-01 and PDF-01 (A–D) plus TUI-01 (A/B) and HTTP-01 (C/D) per language track and platform with intake, target environment and checks._ |
| Persönliche Abnahme A–D / Personal acceptance A–D | _prüfende Person und Übergabeumfang planen, vor Restarbeiten anhalten / plan reviewer and handoff scope, pause before closeout_ |
| Übernommene Regeln für diesen Lauf / Adopted rules for this run | _ID, Szenario/Sprache und geplante Gegenprobe; falls keine passen: kurz begründen / ID, scenario/language and planned check; if none apply, briefly explain_ |
| Bereinigung beauftragt? / Cleanup authorized? | _Nein; eigener späterer Auftrag / No; separate later request_ |

**DE:** Lies die [Feldlehren](README.md#feldlehren-aus-szenario-a) und den letzten verfügbaren Laufbericht. Übernimm nur Regeln, die zu diesem Szenario, der Sprache und dem Ausführungsort passen. Übernimm keine alten Testergebnisse oder Freigaben. Ist eine Beobachtung noch offen, kannst du eine Gegenprobe einplanen, aber sie nicht als bestanden eintragen.

**EN:** Read the [field lessons](README.md#field-lessons-from-scenario-a) and the latest available run report. Carry forward only rules relevant to this scenario, language and execution location. Do not copy old results or approvals. For an open observation, plan a follow-up check without recording a pass.

## Startentscheidung / Start decision

**DE:** _Freigabe, Datum, genaue Run-ID und Startumfang eintragen. Fehlt ein Pflichtwert oder eine technische Vorprüfung, bleibt der Lauf blockiert. Dokumentationsreview allein erteilt keine Startberechtigung._

**EN:** _Record approval, date, exact run ID and start scope. A missing required field or technical preflight blocks the run. Documentation review alone does not authorize a start._
