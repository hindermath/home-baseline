# ABS-DD Repository Template Ecosystem

[Vier weitere Startprojekte / Four additional starters](../examples/repository-templates/qualification-stage2.md)

[Vier Lernprojekte und JSON-Austausch 1.1 / Four starters and JSON exchange 1.1](../examples/repository-templates/qualification-1.1.md)

[Zielprüfungen und VoiceOver 1.0.1 / Target checks and VoiceOver 1.0.1](../examples/repository-templates/acceptance.md)

[Startprojekte erzeugen und prüfen / Generate and test starters](../examples/repository-templates/README.md) · [Python und PowerShell 7 / Python and PowerShell 7](../examples/repository-templates/powershell.md)

Stand / Date: 2026-12-17 · Modell / model 1.0 · [Prüfergebnisse / Test results](absdd-template-lab.md)
Owner: Level-0 Maintainer. [#418](https://github.com/hindermath/home-baseline/issues/418), [#416](https://github.com/hindermath/home-baseline/issues/416).
[Bestandsaufnahme der Piloten / Pilot inventory](absdd-template-pilot-inventory.md).

## Deutsch

### Zweck und Grenzen

Dieses Modell beschreibt die geplante Vorlagenfamilie, nicht eine bereits freigegebene Vorlage. Eine Repository-Vorlage ist ein reproduzierbarer Startpunkt für ein neues Projekt. Sie ist weder eine Kopie der gesamten Arbeitshistorie noch ein Ersatz für die projektspezifische Architektur. Vor einer Umsetzung sind die [Constitution](../../constitution.md), der [Source-/Runtime-Vertrag](source-and-home-runtime.md) und die [Dokumentations-Governance](../documentation-governance.md) zu lesen. Das Vorlagenlabor zeigt die geprüften Bausteine und die offenen Schritte vor einer Freigabe.

```mermaid
flowchart TD
    HB["LEVEL 0 – home-baseline<br/>System of Record, zentrale Governance, Standards und Qualität"]
    subgraph COMMON["Gemeinsamer ABS-DD-Baukasten"]
      SK["Spec-Kit-Presets"]
      AI["Agenten-Integration"]
      SEC["Security & A11Y"]
      CI["CI/CD & Dependabot"]
      STAT["Statistiken & Evidenz"]
      ARCH["Architektur & Tests"]
    end
    HB --> COMMON
    subgraph CAND["Spezialisierte Repository-Vorlagen – Kandidaten"]
      TPL["TinyPl0<br/>Compilerbau – PILOT A"]
      TC["TinyCalc<br/>Interpreter – PILOT B"]
      INV["InventarWorkerService<br/>.NET Worker Services"]
      TUI["TuiVision<br/>Text User Interfaces"]
      PS["CommandLab · Show-CommandTui400<br/>PowerShell-Module"]
      IMG["SandboxLab · absdd-image-sandbox<br/>Container & Build-Umgebungen"]
      AOC["HandoffLab · Agent Operations Cockpit<br/>Agenten-Orchestrierung"]
      PRE["PresetLab · Spec-Kit-Presets<br/>Governance-Erweiterungen"]
    end
    COMMON --> CAND
    CAND --> NEW["Neue ABS-DD-Projekte<br/>Passende Bausteine und einheitliche Governance"]
    classDef pilot fill:#dbeafe,stroke:#2563eb,stroke-width:3px,color:#1e3a8a
    class TPL,TC pilot
```

Textalternative: Level 0 (home-baseline) verwaltet die verbindlichen Standards und den gemeinsamen Baukasten aus Spec-Kit-Presets, Agenten-Integration, Security und Barrierefreiheit (A11Y), CI/CD und Dependabot, Statistiken und Evidenz sowie Architektur und Tests. Daraus beziehen spezialisierte Vorlagen passende Bausteine. Die gleichrangigen Piloten sind TinyPl0 (Compilerbau) und TinyCalc (Interpreter). Weitere Kandidaten sind InventarWorkerService (.NET Worker Services), TuiVision (Textoberflächen), Show-CommandTui400 (PowerShell-Module), absdd-image-sandbox (Container und Build-Umgebungen), Agent Operations Cockpit (Agenten-Orchestrierung) und Spec-Kit-Presets (Governance-Erweiterungen). Neue Projekte erhalten nur die zu ihrem Scope passenden Teile. Pfeile zeigen konzeptionelle Abhängigkeiten, nicht automatische Rollouts; die Pilotrolle steht im Text, nicht nur in Farbe.

### Verantwortungs- und Verteilungsgrenzen

| Ebene | Verantwortung |
|---|---|
| Level 0 | Kanonisches Modell, Profile, Regeln, Bootstrap und gemeinsame Prüfkriterien. Keine neue parallele Governance. |
| Level 1 | Zusammensetzung des Workspaces, keine eigenständige Produktvorlage. |
| Level 2 | Facharchitektur, Produktcode, variantenspezifische Verträge und aktuelle Nachweise; Referenzprojekte bleiben in Entwicklung. |
| Vorlagen-Payload | Explizit erlaubte, versionierte Dateien und Parameter, Herkunft und Lizenz; keine historischen Nachweise als neue Evidenz. |

Die bereits vorhandenen Bootstrap-Skripte (`scripts/bootstrap-project.sh`, `scripts/bootstrap-project.ps1`) und der bestehende Preset-Katalog sind der Ausgangspunkt. GitHub-Template-Erzeugung, lokale Parametrisierung/Bootstrap und Spec-Kit-Einstieg sind getrennte Schritte. Das bestehende Pending-Lastenheft [Level-0-Checkout und Public-Template-Erstellung](../../Lastenheft_Level-0-Checkout-und-Public-Template-Erstellung.md) wird nicht gestartet oder dupliziert.

### Qualifikationsvertrag

| Stufe | Bedeutung | Nachweis |
|---|---|---|
| T1 Template Enabled | GitHub-Eigenschaft ist aktiv | Aktuelle Repository-Metadaten und explizite Freigabe. Kein Qualitätsnachweis. |
| T2 Template Ready | Bereinigte, parametrisierbare Vorlage, reproduzierbarer Start | Versionsgebundener Payload, Parametervertrag, frische isolierte Instanz, Positiv-/Negativtests, kein Identitäts- oder Secret-Leak. |
| T3 ABS-DD Qualified Template | T2 plus anwendbare ABS-DD-Qualitätsverträge erfüllt | Frische projektspezifische Build-, Test-, CI-, Security-/GSDB-, A11Y-, Statistik- und Spec-Kit-Evidenz, Review und Entscheidung. |

T1 ist eine separate Hosting-Eigenschaft, keine Vorbedingung, die vor T2 aktiviert werden soll. T2/T3 sind unabhängig davon qualifizierbar. Fehlende, nicht überprüfbare oder veraltete Evidenz ist Open bzw. Blocked, niemals Pass. Ein N/A benötigt einen nachvollziehbaren Scope und Review. Kein Template wird durch dieses Modell als qualifiziert eingestuft.

| ID | Prüfkriterium | Erwarteter Beleg / Negativfall |
|---|---|---|
| Q01 | Quelle, Version, Lizenz und Allowlist | Exakter Quell-SHA, Payload-Digest, Lizenz/Attribution, reproduzierbarer Dateivergleich; zusätzliche Datei muss blockieren. |
| Q02 | Parametrisierung | Expliziter Name, Namespace, Paket-ID, Owner/Remote, Sichtbarkeit, Zielplattform und Preset-Profil; ungültige oder fehlende Werte führen zum Stopp. |
| Q03 | Identität und Geheimnisse | Keine übernommenen Secrets, lokalen Pfade, Agentenzustände, alten Remotes, Produktidentitäten, historischen Commits oder Nachweise; Lizenzattribution bleibt erhalten. Test mit synthetischen Markern. |
| Q04 | Neue Instanz | Zweimal in isolierten leeren Zielen mit gleichen Parametern erzeugen; deterministischen Payload vergleichen (zulässige volatile Metadaten dokumentieren); kein Schreibzugriff auf Piloten. |
| Q05 | Laufzeit und Tests | Anwendbare Registry-Zeile, Build/Test und Negativfälle auf erforderlichen Plattformen (macOS-first, Windows/Linux nach Scope). |
| Q06 | Security / A11Y | Anwendbarkeit aus Constitution, GSDB, Lieferketten- und WCAG-2.2-AA-Prüfungen; offene Nachweise/Abweichungen explizit dokumentieren. |
| Q07 | Spec Kit / Agenten | Katalogprofil und Versionen, Install-/Resolve-Belege, gemeinsame Agentenflächen und neue Intake-Identität; keine aktive Serie kopieren. |
| Q08 | CI, Dependabot und Statistik | Exakter Head/Base, aktuelle Pflichtchecks, Action-Pins, Vertrags-/ABS-DD-Evidenz und frischer Profile-2-Ledger; #416 gilt, fehlender Review oder Drift blockiert. |
| Q09 | Betrieb und Dokumentation | DE/EN, CEFR B2, zugänglicher Einstieg, Initialisierung, Updates, Rollback und Pflegeverantwortung; native und unabhängige Review-Nachweise trennen. |

Jeder Prüfdatensatz enthält Vorlage/Version, Quell- und Instanz-SHA, Payload-Digest, Parameter (ohne Geheimnisse), Kriterium, Anwendbarkeit, Ergebnis (Pass/Fail/Open/N/A), Begründung, Test-/Run-/Artefaktlink und Digest, Plattform, Prüfdatum, Prüfer und Wiedervorlage. Neue Versionen oder geänderte Quellen invalidieren betroffene Evidenz. Relevante Sicherheitsstandards gemäß Constitution prüfen (NIST SSDF, CWE Top 25, GSDB; SBOM/VEX, ASVS, AI-SBOM, Cloud-/Regulatory-Anwendbarkeit nach Scope). Keine Aussage zu Zertifizierung. #416 ist für die Wartungs- und Merge-Evidenz maßgeblich; keine zweite Gate-Implementierung.

### Platzierung und Wartung – Entscheidungsvorschlag

| Option | Nutzen | Risiko |
|---|---|---|
| Referenzprojekt direkt als GitHub-Template | Einfacher Einstieg | Kopiert womöglich Produktidentität, Feature-Zustand und historische Evidenz; starke Kopplung. |
| Versionierter Allowlist-Payload aus Referenzprojekt | Kontrollierbare Extraktion, Quellnachweis, Features bleiben unberührt | Zusätzlicher Export-/Drift-Test erforderlich. |
| Eigenes dediziertes Template-Repo | Klare Ownership und Releases | Synchronisationsaufwand, neue Repositories und Veröffentlichung benötigen Freigabe. |

Empfehlung zur Entscheidung: zuerst isolierter Allowlist-Payload als Prototyp, über vorhandenen Bootstrap/Profile initialisieren; dediziertes Template-Repo erst nach Pilotabnahme erwägen. Produkt-Feature-Lieferungen sind keine automatische Promotion. Bei neuen Features Muster und Lizenz prüfen, Payload-Diff reviewen, aktuelle Instanz neu erzeugen, Q01–Q09 betroffene Nachweise erneuern; Upgrade für bestehende Instanzen ist ein separater kontrollierter Vorgang. Kein Flag-Wechsel oder Rollout. Bei Versionsdrift stoppen und die Quellen abgleichen. Nur Thorsten entscheidet Freigabe, Platzierung und weitere Kandidaten.

## English

### Purpose and boundaries

This model describes a proposed family of repository templates, not approved templates. A template is a reproducible starting point for a new project, not a copy of the complete work history or a substitute for product architecture. Read the Constitution, source/runtime contract and documentation governance linked above. The template lab shows the components tested and remaining steps before approval.

Text alternative to the diagram: Level 0 (home-baseline) owns standards and the shared building blocks: Spec Kit presets, agent integration, security and accessibility, CI/CD and Dependabot, statistics and evidence, architecture and tests. Specialised templates use the relevant blocks. The equal pilots are TinyPl0 (compiler construction) and TinyCalc (interpreter). Other candidates are InventarWorkerService (.NET worker services), TuiVision (text user interfaces), Show-CommandTui400 (PowerShell modules), absdd-image-sandbox (containers and build environments), Agent Operations Cockpit (agent orchestration), and Spec Kit presets (governance extensions). New projects receive only suitable blocks. Arrows describe conceptual dependencies, not automatic rollouts; pilot roles are conveyed in text as well as color.

Level 0 owns the model, profiles, rules, bootstrap and shared criteria without duplicating governance. Level 1 composes workspaces; Level 2 owns domain architecture, product code, variant-specific contracts and current evidence. Template payloads consist of explicitly allowed, versioned files and parameters with provenance and licensing; old evidence cannot qualify a new instance. Reuse the existing Bash/PowerShell bootstrap and preset catalog. Hosting template creation, local parameterisation/bootstrap and Spec Kit entry are separate. Do not start or duplicate the pending Level 0 checkout/public template intake.

### Qualification contract

T1 (Template Enabled) means an approved hosting flag is active, verified by current repository metadata; it is not quality evidence or a prerequisite before T2. T2 (Template Ready) means a cleaned, parameterised template with reproducible isolated creation and positive/negative tests. T3 (ABS-DD Qualified Template) adds fresh applicable build, test, CI, security/GSDB, accessibility, statistics and Spec Kit evidence, review and decision. Unknown, stale or inaccessible evidence is Open/Blocked, never Pass. Justify and review N/A. No candidate is qualified by this draft.

| ID | Criterion | Evidence / negative case |
|---|---|---|
| Q01 | Source, version, license, allowlist | Exact source SHA, payload digest, license/attribution, reproducible file comparison; reject extra files. |
| Q02 | Parameters | Explicit name, namespace, package ID, owner/remote, visibility, platform and preset profile; reject invalid or missing values. |
| Q03 | Identity and secrets | No copied secrets, local paths, private agent state, old remotes, product identity, historical commits or evidence; preserve legal attribution; test synthetic markers. |
| Q04 | Fresh instance | Generate twice in isolated empty targets, compare deterministic payload (document allowed volatile metadata), never write to reference projects. |
| Q05 | Runtime and tests | Applicable registry row, build/test and negative tests on required platforms (macOS-first, Windows/Linux when in scope). |
| Q06 | Security / A11Y | Constitution applicability, GSDB, supply-chain and WCAG 2.2 AA checks, explicit open evidence and exceptions. |
| Q07 | Spec Kit / agents | Catalog profile and versions, install/resolve evidence, shared agent surfaces and fresh intake identity; no copied active series. |
| Q08 | CI, Dependabot and statistics | Exact head/base, current required checks, action pins, contract/ABS-DD evidence and fresh Profile 2 ledger; #416 applies; drift or missing review blocks. |
| Q09 | Operations and documentation | Equivalent DE/EN, CEFR B2, accessible entry, initialization, updates, rollback and ownership; distinguish native and independent review evidence. |

Record template/version, source/instance SHA, payload digest, parameters without secrets, criterion, applicability, result (Pass/Fail/Open/N/A), rationale, test/run/artifact link and digest, platform, date, reviewer and reevaluation trigger. New versions or changed sources invalidate affected evidence. Evaluate Constitution standards (NIST SSDF, CWE Top 25, GSDB; SBOM/VEX, ASVS, AI-SBOM, cloud and regulatory applicability according to scope). No certification claim. #416 governs maintenance and merge evidence; do not implement a second gate.

### Placement and maintenance proposal

Directly enabling the reference project is simple but risks copying product identity, active feature state and stale evidence. A versioned allowlist payload enables controlled extraction and source traceability without interrupting feature work, but needs export/drift tests. A dedicated template repo provides clean ownership and releases at the cost of synchronization and separate publication approval. Recommend first an isolated allowlist-payload prototype initialized through existing bootstrap/profiles; consider a dedicated repo only after pilot acceptance. Feature deliveries never automatically promote patterns: review reusable patterns and licenses, review payload diff, regenerate a fresh instance, renew affected Q01–Q09 evidence; upgrades of existing instances are separately controlled. Stop on drift. No flag changes or rollout. Thorsten retains approval of placement and expansion.
