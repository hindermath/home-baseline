# Pilotinventur / pilot inventory – TinyPl0 and TinyCalc

2026-12-15 · Review draft for [#418](https://github.com/hindermath/home-baseline/issues/418). [Architecture and qualification contract](absdd-repository-template-ecosystem.md).

## Commitgebundene Ausgangslage / commit-bound baseline

- [Home Baseline] (Level 0): [6f68b7b8e1721a360ec1e4a5a8ae879d3a8a9af1](https://github.com/hindermath/home-baseline/commit/6f68b7b8e1721a360ec1e4a5a8ae879d3a8a9af1)
- TinyPl0: [6772e1428c12379d654e33acb56ef3b34b1b14a4](https://github.com/hindermath/TinyPl0/commit/6772e1428c12379d654e33acb56ef3b34b1b14a4)
- TinyCalc: [94ca30fb60586936952f16471adb5c12d4aa7b92](https://github.com/hindermath/TinyCalc/commit/94ca30fb60586936952f16471adb5c12d4aa7b92)

Evidence scope: GitHub connector, Git tree and selected source files at the commits above; public open-PR search at observation time. No full checkout, build, runtime, native platform or ABS-DD test. Tree listing confirms presence, not successful execution. No access to unpushed local feature work.

## Deutsch

### Bestätigte Gemeinsamkeiten und Unterschiede

| Baustein | TinyPl0 | TinyCalc | Vorschlag |
|---|---|---|---|
| Toolchain | [global.json](https://github.com/hindermath/TinyPl0/blob/6772e1428c12379d654e33acb56ef3b34b1b14a4/global.json), [Directory.Build.props](https://github.com/hindermath/TinyPl0/blob/6772e1428c12379d654e33acb56ef3b34b1b14a4/Directory.Build.props) | [global.json](https://github.com/hindermath/TinyCalc/blob/94ca30fb60586936952f16471adb5c12d4aa7b92/global.json), [Directory.Build.props](https://github.com/hindermath/TinyCalc/blob/94ca30fb60586936952f16471adb5c12d4aa7b92/Directory.Build.props) | Gemeinsames .NET 11 SDK/C# 15 Profil aus Registry; Versionsmetadaten getrennt. |
| Core | [docs/ARCHITECTURE.md](https://github.com/hindermath/TinyPl0/blob/6772e1428c12379d654e33acb56ef3b34b1b14a4/docs/ARCHITECTURE.md): Lexer, Parser, SymbolTable, CodeGen, P-Code | [src/MicroCalc.Core/MicroCalc.Core.csproj](https://github.com/hindermath/TinyCalc/blob/94ca30fb60586936952f16471adb5c12d4aa7b92/src/MicroCalc.Core/MicroCalc.Core.csproj), getrennte Engine und FormulaEvaluator | Gemeinsames Entwurfsmuster Core/Host/Tests, keine pauschale Codezusammenführung; Sprach- und Formelsemantik getrennt. |
| Runtime | [src/Pl0.Vm/Pl0.Vm.csproj](https://github.com/hindermath/TinyPl0/blob/6772e1428c12379d654e33acb56ef3b34b1b14a4/src/Pl0.Vm/Pl0.Vm.csproj): separate VM, Core-Referenz und Paketversionsbindung | [src/MicroCalc.Tui/MicroCalc.Tui.csproj](https://github.com/hindermath/TinyCalc/blob/94ca30fb60586936952f16471adb5c12d4aa7b92/src/MicroCalc.Tui/MicroCalc.Tui.csproj): Terminal.Gui 2.6.0, Core-Referenz und CALC.HLP | Varianten behalten; VM und Terminaloberfläche optional, nicht austauschbar. |
| Tests | Tree: tests/Pl0.Tests, tests/a11y, tests/data | Tree: tests/MicroCalc.Core.Tests, tests/MicroCalc.Tui.Tests | Gemeinsamer Test-/CI-Vertrag, eigene Fixtures und Smoke-Pfade. |
| Dokumentation | README, Architektur, DocFX/Pages Workflow, NuGet-Readmes | README, DocFX-Template, [docs/architecture/tui-functional-contract.md](https://github.com/hindermath/TinyCalc/blob/94ca30fb60586936952f16471adb5c12d4aa7b92/docs/architecture/tui-functional-contract.md) | Gemeinsame DE/EN-B2-/A11Y-Struktur; produktbezogene Inhalte neu erzeugen. |
| CI/Governance | .github/workflows/ci.yml, homogeneity-check, release-please, gitleaks, secret-scan, project-statistics-proof | dieselben Kernfamilien; zusätzlich gsdb-pilot-contracts, model-routing-installation, project-statistics-pilot-native-proof | Level 0 als Quelle, tatsächliche Job-/Pin-/Permissions-Verträge vor Übernahme vergleichen; keine pauschale Workflow-Kopie. |
| Presets | 14 Verzeichnisse im .specify/presets Tree (ohne .registry) | dieselben 14 IDs sichtbar | Zentraler Profilkatalog, nicht blind Ordner kopieren; Installation, Priorität und Version je Profil separat verifizieren. |
| Lizenz | [LICENSE](https://github.com/hindermath/TinyPl0/blob/6772e1428c12379d654e33acb56ef3b34b1b14a4/LICENSE) MIT | [LICENSE](https://github.com/hindermath/TinyCalc/blob/94ca30fb60586936952f16471adb5c12d4aa7b92/LICENSE) MIT | Ursprüngliche Attribution erhalten; Abhängigkeiten und eingebettete Referenzen separat prüfen. |

Beide SDK-Dateien pinnen 11.0.100 mit latestFeature und allowPrerelease=false. Beide Core-Projekte verwenden net11.0, Nullable und XML-Dokumentation. TinyCalc setzt Release-CS1591 als Fehler und eigene Versionswerte in Directory.Build.props; TinyPl0 nutzt separate Paketversionierung und explizite PackageId/RepositoryUrl. Diese Identitäten müssen bei Vorlagenerzeugung neu gesetzt werden. Der Tree belegt die Präsenz der Test- und Workflowpfade, nicht deren Gleichheit oder Wirksamkeit.

### Wiederverwendbare Erfahrungen aus Features

- TinyPl0: Architektur beschreibt Parser-Grenzen, begrenzbare VM-Ressourcen; Core/VM-Paketvertrag und genaue Versionsbindung in den Projektdateien sind konkrete Muster für modulare Bibliotheken. Nicht ungeprüft PL/0-Grammatik, P-Code, Paket-ID oder historische Attribution in fremde Projekte übertragen. Der aktuelle Manifeststand hat sieben Completed, ein Eligible (VM Float64) und 28 Blocked. Keine Aussage über lokale Umsetzung.
- TinyCalc: TUI-Funktionsvertrag beschreibt instanzgebundene Session, Framework-Eingaben, read-only Beobachtung und TerminalStateLease; der aktuelle Main-Merge #156 konsolidiert den Zellfunktionen-/RPN-Roadmap. Der Manifeststand hat fünf Completed, ein Eligible (A11Y TUI) und 22 Blocked; Rename MicroCalc/TinyCalc und Zellfunktions-/RPN-Intakes sind Blocked. Diese geplanten Features sind keine schon implementierten Bausteine. TUI-Testmuster nur für passende Variante prüfen, nicht CALC.HLP oder konkrete Formelsemantik kopieren.
- GitHub-open-PR-Snapshot: TinyPl0 #169/#170/#171 Dependabot und #151 Release; TinyCalc #158/#159 Dependabot und #149 Release. Keine in dieser Suche sichtbaren offenen Feature-PRs; dies schließt lokale Arbeit nicht aus. Alle bleiben unverändert.

Manifeste: [requirements/intakes/series/tinypl0-delivery/manifest.json](https://github.com/hindermath/TinyPl0/blob/6772e1428c12379d654e33acb56ef3b34b1b14a4/requirements/intakes/series/tinypl0-delivery/manifest.json), [requirements/intakes/series/tinycalc-delivery/manifest.json](https://github.com/hindermath/TinyCalc/blob/94ca30fb60586936952f16471adb5c12d4aa7b92/requirements/intakes/series/tinycalc-delivery/manifest.json).

### Spec-Kit-Bausteine

Verbindlicher Ausgangspunkt ist die [scripts/config/spec-kit-governance-presets.json](https://github.com/hindermath/home-baseline/blob/6f68b7b8e1721a360ec1e4a5a8ae879d3a8a9af1/scripts/config/spec-kit-governance-presets.json) (acht Standard-Presets: Security, Architecture, iSAQB, A11Y, Cross Platform, Agent Parity, Autonomous Run, Parallel Autonomous Run). Beide Piloten zeigen zusätzlich Model Routing, Intake Authoring/Review/Sequencing, Project Statistics und Secure Development Assurance in ihren Trees. Level 0 zeigt außerdem Constitution Governance. Die zusätzliche Präsenz begründet keine pauschale Pflichtinstallation; die zulässigen Profile werden aus der Registry und dem geltenden Projekt-Scope ausgewählt, und die jeweiligen Installationsbelege müssen vor Aufnahme geprüft werden. Der bestehende Bootstrap ([scripts/bootstrap-project.sh](https://github.com/hindermath/home-baseline/blob/6f68b7b8e1721a360ec1e4a5a8ae879d3a8a9af1/scripts/bootstrap-project.sh)) kennt Preview, Projektname, Sprache, Profil und No-Remote; Windows-Parität und Template-Parametervertrag sind noch zu testen. Das Level-0-Checkout-Intake ist Pending und bleibt so.

### Getrennte Gap-Listen

| Prüfkriterium | TinyPl0 | TinyCalc | Owner |
|---|---|---|---|
| Q01/Q02/Q03 | Open: Core/Vm-NuGet IDs, Release-/Repo-URLs, Paketbindung, PL/0-Identität und Fixture-/Lizenzinventur | Open: MicroCalc/TinyCalc-Namenswechsel, Versionsfelder, CALC.HLP und TUI-Ressourcen, Inventur | jeweiliger Maintainer |
| Q04 | Open: frische Compiler-Instanz mit isoliertem Paket-Consumer | Open: frische Interpreter-Instanz, Core/TUI getrennt prüfen | Pilot-Maintainer |
| Q05/Q06 | Open: native und ABS-DD-/GSDB-Prüfung, Parser-/VM-Grenzen und CLI/IDE-A11Y | Open: Engine, UI-Interaktionen, Terminal-Restore, native und ABS-DD-/GSDB-Prüfung | Pilot-Maintainer und Reviewer |
| Q07 | Open: exakte Preset-/Intake-Initialisierung ohne historische Nachweise | Open: gleiche Kriterien, eigenes Profil/Intakes | Level 0 und Pilot-Maintainer |
| Q08 | Open: #416/417; Statistik-Drift bei Dependabot dokumentiert, kein aktueller Template-Nachweis | Open: #416/417; Statistik-Drift bei Dependabot dokumentiert, kein aktueller Template-Nachweis | Level 0 / CI |
| Q09 | Open: neue Anleitung, unabhängiges Review und Owners | Open: neue Anleitung, unabhängiges Review und Owners | Level 0 / Pilot-Maintainer |

T1: Hosting-Eigenschaft separat prüfen und nur auf explizite Freigabe ändern. T2/T3: für beide nicht nachgewiesen. Keine Ausweitung. Nächste Aktion: Quellen auf aktualisierten Main-Stand bringen, Allowlist und Parametervertrag pro Pilot im autorisierten isolierten Entwurf prüfen; negative Fälle Q01–Q09 aus Architekturmodell aufnehmen, danach Pilotinstanzen ohne Remote erzeugen.

## English

The commit links and table above are the evidence index. Both pilots have identical SDK pins 11.0.100 (latestFeature, no prerelease), C# 15, net11.0 cores, nullable and XML docs. Their shared design candidates are the Core/host/test boundary, DE/EN B2 documentation and scope-aware test/CI governance. TinyPl0 has lexer/parser/symbol/code generation, a separate P-code VM, CLI and IDE, plus its own NuGet identifiers and version binding. TinyCalc has a separate calculation engine and formula evaluator, Terminal.Gui 2.6.0, CALC.HLP, dedicated Core/TUI tests and Release CS1591 enforcement. Keep runtime semantics, package metadata, fixtures, and product documentation specific; do not merge code merely on naming similarity. The workflow paths establish presence only, not identical pins, permissions or successful execution. Preserve MIT attribution and separately assess third-party licenses.

TinyPl0's documented resource bounds and separately version-bound Core/VM packages are concrete patterns for a library/host template. Its committed manifest has 7 Completed, 1 Eligible (VM Float64), 28 Blocked. TinyCalc's TUI contract describes instance-bound sessions, framework input, read-only observation and terminal restoration. Main merge #156 consolidated the cell-function/RPN roadmap, not a proof of implementation; 5 Completed, 1 Eligible (TUI A11Y), 22 Blocked including the rename and cell/RPN intakes. The open GitHub PR snapshot above includes dependency and release PRs only; it cannot expose unpushed local work. Leave all work untouched.

Use the central eight-preset catalog linked above, not copied folders: Security, Architecture, iSAQB, A11Y, Cross Platform, Agent Parity, Autonomous Run and Parallel Autonomous Run. Both pilot trees include Model Routing, Intake Authoring/Review/Sequencing, Project Statistics and Secure Development Assurance beyond those eight; Level 0 also shows Constitution Governance. Presence is not an installation/behavior claim or a mandate; verify profile, version, priorities and installation evidence from the registry. Existing bootstrap supports preview, name, language, profile and no remote; test Windows parity and parameter contracts. Leave the pending checkout intake unchanged.

Separate gaps: both pilots lack Q01–Q09 qualification evidence. TinyPl0 needs package ID, release/URL and version binding cleanup and isolated compiler/package-consumer checks including parser/VM resource limits and CLI/IDE accessibility. TinyCalc needs identity/version and resource cleanup (including pending rename), isolated Core/TUI checks including terminal restoration and interaction coverage. Each needs source/license/secret inventory, fresh scoped preset and intake initialization, native and ABS-DD/GSDB proof, documentation and independent review. Resolve CI/statistics/merge evidence under #416/#417; historical Dependabot drift observations do not constitute fresh template evidence. Owners are each pilot maintainer plus Level 0 for shared profiles and CI, and independent reviewers for acceptance. T1 flag state is a separate review and explicit approval; T2/T3 are not established. Next action: refresh commits, review an isolated allowlisted payload and parameter contract per pilot, include negative tests Q01–Q09, then generate local instances without remotes. No expansion or promotion.
