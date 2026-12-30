# Merkliste für die Preset-Auswertung / Preset review candidates

## Deutsch

**Offen für die Auswertung nach B2.** Dies sind Prüffragen aus der
Quellensichtung, keine Feldtestergebnisse oder neuen Preset-Regeln.
Vergleiche jede Idee zuerst mit der dann installierten Version. Halte im
[Rückblick](run-report-template.md) vorhandene Abdeckung, Lücke und Gegenprobe
fest. Übernimm nur projektübergreifende Regeln in ein Preset. Konkrete
Frameworks, Tastensequenzen und Rechnerbeispiele bleiben im [Runbook](README.md).

| Preset | Prüffrage und Gegenprobe |
|---|---|
| Autonomous Run | Muss eine geänderte Referenzausgabe fachlich erklärt werden? Ersetze in einer Testkopie den Sollwert ohne Begründung und prüfe die Reaktion. |
| A11Y | Trennt der Nachweis semantische Lesereihenfolge, tatsächliche Bedienung und Hilfsmittel? Prüfe den Fall einer korrekten Textfolge bei falschem Fokus. |
| Secure Development Assurance | Verlangen unterdrückte Fehler und Ausnahmen von Sicherheitsregeln eine prüfbare Begründung? Vergleiche je einen begründeten und unbegründeten Fall. |
| Constitution | Lässt sich eine technisch erzwungene Regel bis zu ihrem Zweck und ihrer Prüfung zurückverfolgen? Suche eine Prüfung ohne zugeordnete Regel. |
| Agent Parity | Können mehrere Agenten eine gemeinsame Quelle verwenden? Prüfe auch abweichende Kopien und auf Plattformen ohne symbolische Links erzeugte Dateien. |
| Architecture | Fallen nach einer Architekturänderung überholte Annahmen in Tests und Dokumentation auf? Behalte probeweise eine widersprechende alte Prüfung bei. |
| Cross-Platform | Führt ein plattformspezifischer Fehler zu einem passenden Regressionstest? Prüfe, wie ein fehlender nativer Lauf dokumentiert wird. |
| Project Statistics | Werden Ausführungsumgebung und Prüfart getrennt gezählt? Vergleiche Simulation, nativen Lauf und Wiederholung desselben Tests. |

### Vorschläge für die gemeinsame Auswertung von B2

**Erst nach Thorstens persönlicher Gesamtabnahme von B2 und vor jeder Bereinigung**
die Vorschläge anhand der noch verfügbaren Pakete, Arbeitsstände und
Prüfprotokolle auswerten. Dazu die acht Prüffragen oben nutzen. Im
[Gesamtbericht](run-report-template.md) je ID den vorhandenen Stand, Beleg oder
Prüflücke, Nutzen, Aufwand, Risiko und die Empfehlung festhalten. Doppelte
Befunde zusammenführen. Abnahmerelevante Fehler von späteren Verbesserungen
trennen und die Entscheidungen mit Thorsten abstimmen. Umsetzung und
[Bereinigung](acceptance.md) brauchen jeweils einen eigenen Auftrag.

| ID | Priorität | Bereich und Gegenprobe |
|---|---|---|
| B2-01 | Hoch | **Architecture und Secure Development Assurance.** Verfolge eine Regel von der Begründung im Entscheidungsprotokoll (ADR) über die ausführbare Prüfung bis zur unabhängigen Gegenprobe. Prüfe bei Ablösung, welche Ausnahmen und Tests entfallen. Bestehende Nachweise verknüpfen und ihre Historie bewahren. |
| B2-02 | Hoch | **Level 0 und Runbook A/B.** Vergleiche Eingabe, Fokus, Größenwechsel und Fehlerkorrektur über alle sechs Sprachpfade. Prüfe, ob ein gemeinsamer Interaktionsvertrag mit je einem Framework-Adapter genügt. Vergleiche erwartete und beobachtete Bildschirminhalte je Schritt, ohne identische Gestaltung zu verlangen. |
| B2-03 | Mittel | **A11Y und Runbook A–D.** Verknüpfe über dieselbe Fall-ID die semantische Prüfung mit den getrennten Beobachtungen zu Tastatur, Screenreader und Braille. Fehlende Prüfungen bleiben offen. Automatische Ergebnisse allein belegen keine Konformität. |
| B2-04 | Mittel | **Cross-Platform und CI/CD.** Trenne Testergebnis und Herkunft. Zähle ausgeführte, übersprungene und wiederverwendete Prüfungen getrennt. Prüfe, ob ein Paket pro exakter Build-Konfiguration genügt. Vor Wiederverwendung Quellstand, Plattform, Architektur, Toolchain, Abhängigkeiten, Optionen und Paketprüfsumme abgleichen. Pflichtprüfungen bleiben verbindlich. |
| B2-05 | Niedrig | **Agent Parity.** Prüfe zuerst, ob unabhängiger Sollbestand und Paritätsprüfung eine veraltete Kopie erkennen. Gemeinsame Quellen beobachten und Windows-Portabilität beachten. Keine Umstellung auf symbolische Links vorgesehen. |
| B2-06 | Niedrig | **Level 0 und Programmierhandbücher.** Prüfe anhand einer passenden Übung, ob Lernende das Ergebnis vorhersagen, eine Änderung durchführen und das Ergebnis selbst nachprüfen können. Den [bestehenden Lernteil](../../programming-handbooks.md) nutzen und nur bei einer belegten Lücke ergänzen. |
| B2-07 | Hoch | **Autonomous Run Governance und Parallel Autonomous Run Governance.** Prüfe, wie sich eine erneut ausgestellte Übergabe auf abhängige Nachweise auswirkt. Siehe Gegenprobe unten. |
| B2-08 | Hoch | **Autonomous Run und Cross-Platform.** Bei Rust 003 fehlte das ursprüngliche Build-Artefakt für den Bytevergleich. Prüfe vor der Übergabe, welche Dateien der Folgeschritt braucht. Stelle sie mit Herkunft und Prüfsummen in einer leeren Arbeitskopie wieder her. Fehlt das Original, muss die Prüfung das vor dem Build melden. Ein neuer Build belegt keine Identität mit dem Original. |
| B2-09 | Hoch | **Secure Development Assurance und Security Scan.** Bei C# 004 meldete die Prüfung eine fehlende .NET-Lockdatei, bei Java 004 scheiterte die Compilerprüfung. Prüfe Abhängigkeiten und Compileroptionen früh im tatsächlichen Prüfverzeichnis. Vergleiche vollständige und unvollständige Pakete. Kann die Diagnose einen Paketierungsfehler von einem Produktfehler unterscheiden? |
| B2-10 | Hoch | **Autonomous Run und Parallel Autonomous Run.** Bei Swift 002 enthielt der gemeldete Dokumentationspfad ein unerwartetes Anführungszeichen. Vergleiche die erwarteten Pfade mit den erkannten. Prüfe Dateien mit Leerzeichen, zitierte Markdown-Verweise, Verzeichnisse und fehlende Ziele. Gültige Verweise müssen auflösbar bleiben, fehlende oder unzulässige Ziele die Übergabe sperren. |
| B2-11 | Hoch | **Autonomous Run und A11Y.** Bei Go 004 fehlten trotz vollständiger Aufgabenliste die Zifferngrenze und die Korrekturhilfe. Prüfe, ob die Validierung einen reproduzierbaren Fehler an die freigegebene Implementierungsphase zurückgibt. Bewahre den Fehlversuch auf. Wiederhole nach der Korrektur den konkreten Fall und die betroffenen Prüfungen. Stoppe bei fehlender Befugnis oder erreichtem Wiederholungslimit. |

#### B2-07 · Wiederaufnahme nach erneuerter Übergabe

In B2 bezogen sich die Nachweise für Schritt 002 nach der erneuten Übergabe
von 001 noch auf den alten Stand. Bei C# betraf das die geprüften Änderungen
(AEI109), bei Go die Prüfsumme in Spezifikation und Plan (AEI104).

- **Autonomous Run Governance.** Prüfe in einer Testkopie zuerst eine unveränderte
  Übergabe, dann eine mit neuen Metadaten und schließlich eine mit geändertem
  Inhalt. Welche Nachweise hängen jeweils davon ab? Bewahre die alte Fassung
  mit ihrer Prüfgrundlage. Prüfe jede betroffene Aussage am neuen Stand erneut.
  Das Ersetzen der Prüfsumme allein genügt nicht.
- **Parallel Autonomous Run Governance.** Prüfe mit zwei betroffenen und einer
  unabhängigen Serie, ob die unabhängige Arbeit weiterläuft. Kann jede betroffene
  Serie nach bestandener Nachprüfung bei freiem Platz genau einmal fortfahren?
  Bei gesetztem Stopp oder fehlender Bestätigung darf sie nicht starten.
  Miss ab der Startberechtigung, wie lange ein freier Platz ungenutzt bleibt.
  Erfasse Sperrgrund, Start und bestätigte Übergabe je Serie. Vergleiche die
  getrennten lokalen Koordinatoren aus B2 mit einem einzelnen unveränderten
  Koordinator. Prüfe jeweils die automatische Nachbesetzung und die Einhaltung
  des gemeinsamen Parallelitätslimits.

## English

**Open for review after B2.** These questions come from source inspection.
They are neither field results nor new preset rules. Compare each idea with
the installed version at review time. Record existing coverage, gaps and a
counterexample in the [retrospective](run-report-template.md). Only rules
that apply across projects belong in presets. Frameworks, keystrokes and
calculator examples stay in the [runbook](README.md).

| Preset | Review question and check |
|---|---|
| Autonomous Run | Does changing expected output require an explanation? Replace an expected value in a test copy without justification and check the response. |
| A11Y | Does evidence distinguish semantic reading order, actual operation and assistive technology? Test correct text order with incorrect focus. |
| Secure Development Assurance | Do suppressed errors and safety exceptions need a verifiable reason? Compare justified and unjustified cases. |
| Constitution | Can each enforced rule be traced to its purpose and check? Look for a check with no corresponding rule. |
| Agent Parity | Can several agents share one source? Check divergent copies and files generated on platforms without symbolic links. |
| Architecture | Are obsolete assumptions in tests and documentation detected after an architecture change? Retain a conflicting old check in a test copy. |
| Cross-Platform | Does a platform-specific failure lead to a relevant regression test? Check how a missing native run is recorded. |
| Project Statistics | Are execution environment and test type counted separately? Compare simulation, a native run and a repeated test. |

### Proposals for the joint B2 review

**After Thorsten personally accepts B2 as a whole and before any cleanup**,
review the proposals using the retained packages, working copies and test
logs. Use the eight questions above. Record current coverage, evidence or gaps,
benefit, effort, risk and a recommendation per ID in the
[final report](run-report-template.md). Consolidate duplicates, distinguish
acceptance issues from future improvements and agree on decisions with
Thorsten. Implementation and [cleanup](acceptance.md) each need a separate request.

| ID | Priority | Scope and check |
|---|---|---|
| B2-01 | High | **Architecture and Secure Development Assurance.** Trace a rule from its rationale in an architecture decision record (ADR) to an executable check and an independent counterexample. When replacing a rule, identify obsolete exceptions and tests. Link existing evidence and retain its history. |
| B2-02 | High | **Level 0 and A/B runbook.** Compare input, focus, resizing and error recovery across all six language tracks. Assess a shared interaction contract with one adapter per framework. Compare expected and observed screen content at each step without requiring identical styling. |
| B2-03 | Medium | **A11Y and A–D runbook.** Use the same case ID to link semantic checks to separate keyboard, screen reader and Braille observations. Keep missing checks open. Automated results alone cannot establish conformance. |
| B2-04 | Medium | **Cross-Platform and CI/CD.** Separate test outcome from origin. Count executed, skipped and reused checks separately. Assess building one package per exact build configuration. Before reuse, match source state, platform, architecture, toolchain, dependencies, options and package digest. Required checks remain mandatory. |
| B2-05 | Low | **Agent Parity.** First check whether the independent inventory and parity checker detect a stale copy. Monitor shared source approaches and Windows portability. No switch to symbolic links is planned. |
| B2-06 | Low | **Level 0 and programming handbooks.** Use a relevant exercise to check whether learners can predict an outcome, make a change and verify the result themselves. Expand the [existing practice section](../../programming-handbooks.md) only for a demonstrated gap. |
| B2-07 | High | **Autonomous Run Governance and Parallel Autonomous Run Governance.** Check how reissuing a handoff affects dependent evidence. See the test below. |
| B2-08 | High | **Autonomous Run and Cross-Platform.** Rust 003 lacked the original build artifact for a byte comparison. Identify files needed by the next step before handoff. Restore them with provenance and digests in an empty working copy. A missing original should be reported before building. A fresh build cannot establish identity with a missing original. |
| B2-09 | High | **Secure Development Assurance and Security Scan.** C# 004 reported a missing .NET lockfile and Java 004 failed the compiler check. Check dependencies and compiler options early in the actual verification directory. Compare complete and incomplete packages. Can the diagnostic distinguish packaging errors from product defects? |
| B2-10 | High | **Autonomous Run and Parallel Autonomous Run.** The documentation path reported for Swift 002 contained an unexpected quotation mark. Compare expected and detected paths. Test filenames with spaces, quoted Markdown links, directories and missing targets. Valid links should resolve, while missing or disallowed targets must block handoff. |
| B2-11 | High | **Autonomous Run and A11Y.** Go 004 omitted the digit limit and correction advice despite a completed task list. Check whether validation routes a reproducible defect back to the authorized implementation phase. Preserve the failed attempt, then repeat the exact case and affected checks after the fix. Stop if authorization is missing or the retry limit is reached. |

#### B2-07 · Resuming after a reissued handoff

In B2, evidence for step 002 still referred to the previous version after
step 001 issued a new handoff. This affected the verified change set in C#
(AEI109) and the digest in the Go specification and plan (AEI104).

- **Autonomous Run Governance.** In a test copy, compare an unchanged handoff,
  one with new metadata and one with changed content. Which evidence depends
  on each change? Preserve the previous version and its verification basis.
  Recheck every affected claim against the new state. Replacing the digest
  alone is insufficient.
- **Parallel Autonomous Run Governance.** Use two affected series and one
  independent series. Check that independent work continues. Can each affected
  series resume exactly once when its recheck passes and a slot is free?
  A stop request or missing confirmation must prevent a restart. Measure how
  long a slot stays idle once a series is eligible. Record the reason for
  waiting, start and confirmed handoff per series. Compare the separate local
  coordinators used in B2 with a single unmodified coordinator. Check automatic
  backfill and enforcement of the shared concurrency limit in both cases.

## Quellen / Sources

- [SwiftTUI 0.27.0 · AGENTS.md](https://github.com/SwiftTUI/swift-tui/blob/0.27.0/AGENTS.md)
- [SwiftTUI 0.27.0 · Accessibility](https://github.com/SwiftTUI/swift-tui/blob/0.27.0/docs/ACCESSIBILITY.md)
- [SwiftTUI 0.27.0 · RunLoopTestHarness](https://github.com/SwiftTUI/swift-tui/blob/0.27.0/Sources/SwiftTUITestSupport/RunLoopTestHarness.swift)
