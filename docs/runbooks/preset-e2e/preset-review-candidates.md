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

## Quellen / Sources

- [SwiftTUI 0.27.0 · AGENTS.md](https://github.com/SwiftTUI/swift-tui/blob/0.27.0/AGENTS.md)
- [SwiftTUI 0.27.0 · Accessibility](https://github.com/SwiftTUI/swift-tui/blob/0.27.0/docs/ACCESSIBILITY.md)
- [SwiftTUI 0.27.0 · RunLoopTestHarness](https://github.com/SwiftTUI/swift-tui/blob/0.27.0/Sources/SwiftTUITestSupport/RunLoopTestHarness.swift)
