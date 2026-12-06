# Feature-Spezifikation: Lokale ARM64-Baseline bewerten / Feature specification: Assess the local ARM64 baseline

**Feature / Feature** `033-absdd-arm64-baseline`, Position 7

**Branch / Branch** `codex/033-absdd-arm64-baseline`

**Datum / Created** 2026-12-06

**Status / Status** Spezifiziert; technische Übernahme offen, Position 8 `Blocked`. / Specified; technical adoption open, position 8 `Blocked`.

Verbindliche Eingabe ist das [Lastenheft mit akzeptiertem Specify-Prompt](../../Lastenheft_Secure-Development-Container-Hardening.md).
Der [aktuelle Intake Review](../secure-development-container-hardening-intake-review/intake-review-result.json)
`c8cd9c39-404e-4229-b027-09f929514f79` ist `Ready`: Der Arbeitsauftrag ist
prüfbar. Das ist keine technische Freigabe. Der [Laufzustand](autonomous-run-state.json)
bindet diesen lokalen Auftrag; diese Phase ändert ihn nicht.

*The accepted intake and its Specify prompt define the assignment. Review
`Ready` means the assignment is ready to specify, without technical approval.
The run state binds the local assignment and remains unchanged in this phase.*

## Nutzungsszenarien und Prüfung / User scenarios and testing

### US-001: Entscheidung vorbereiten / Prepare a decision (P1)

Als Home-Baseline-Maintainer möchte ich einen datierten Entscheidungsvermerk
lesen, der den einzigen Kandidaten, seinen Einsatz und alle Pflichtbelege
zusammenführt. So erkenne ich, welche Entscheidung möglich ist und welche
Nachweise fehlen. Ein vollständiger Vermerk mit gesperrter Übergabe ist ein
nützliches, dokumentarisch abnehmbares Ergebnis.

**Eigenständige Prüfung:** Eine prüfende Person kann allein aus dem Vermerk
Kandidat, neun Nachweisstände, Zuständigkeiten und Übergabestatus bestimmen.
**Abnahmefälle:** AC-001 bis AC-004 und AC-008.

*As a Home Baseline maintainer, I need a dated decision record covering the
single candidate, scope and mandatory evidence. A complete documented hold
is a valid documentary outcome. Independent review can identify the candidate,
all nine evidence states, owners and handoff status. See AC-001–AC-004 and AC-008.*

### US-002: Offene Nachweise zuordnen / Assign evidence gaps (P2)

Als technische prüfende Person möchte ich Beobachtung, Konfiguration und
praktischen Funktionsnachweis unterscheiden. Jeder offene Pflichtbeleg
benennt ABS-DD Feature 004 als technische Zuständigkeit, eine nächste Aktion
und eine Wiedervorlage. Dafür muss ich weder Zugangsdaten lesen noch die
Sandbox verändern.

**Eigenständige Prüfung:** Für jede Lücke ist ohne neue Laufzeitprüfung
erkennbar, was fehlt, wer nachliefert und wann erneut geprüft wird.
**Abnahmefälle:** AC-002, AC-005 und AC-007.

*As a technical reviewer, I need observations, stored configuration and runtime
proof kept distinct. Each mandatory gap identifies ABS-DD feature 004, a next
action and reassessment. Review requires no credential access or sandbox
change. See AC-002, AC-005 and AC-007.*

### US-003: Übergabegrenze verstehen / Understand the handoff boundary (P3)

Als verantwortliche Person für Position 8 möchte ich erkennen, ob eine
ausdrücklich bestätigte Übergabe meinen vorgesehenen Einsatz abdeckt.
Bis alle anwendbaren Pflichtbelege und die menschliche Übernahmeentscheidung
vorliegen, bleibt Position 8 `Blocked`. Eigene Projektprüfungen folgen separat.

**Eigenständige Prüfung:** Ein fehlender Pflichtbeleg oder eine fehlende
Übernahmeentscheidung führt im dokumentierten Entscheidungsfall zur Sperre.
**Abnahmefälle:** AC-003, AC-004 und AC-006.

*The position 8 owner needs a confirmed handoff covering the intended use.
Any missing mandatory evidence or adoption decision keeps position 8 `Blocked`.
Project checks remain separate. See AC-003, AC-004 and AC-006.*

### Grenzfälle / Edge cases

- Ein neuerer Commit, ein anderes Profil oder ein anderer Digest ist kein
  Ersatzkandidat. Der Wechsel verlangt eine neue Bewertung. / A newer commit,
  profile or digest requires a new assessment.
- Ein gespeicherter Schalter, `healthy` oder HTTP 200 beweist keine wirksame
  Zugriffssperre. Fehlende Durchsetzung bleibt offen. / Stored settings,
  health and HTTP 200 do not prove access enforcement.
- Ein fehlendes, flüchtiges oder widersprüchliches Protokoll wird als Lücke
  mit Quelle erfasst; es wird nicht durch ältere Plattformbelege ersetzt. /
  Missing, transient or conflicting records stay gaps; older platform evidence
  cannot replace them.
- Ein begründetes `N/A` gilt nur für den bezeichneten Teilaspekt. Es schließt
  keine anderen Pflichtbelege. / A justified N/A covers only its named subitem.

## Anforderungen / Requirements

### Funktionale Anforderungen / Functional requirements

- **FR-001 — Kandidat und Umfang / Candidate and scope:** Der Vermerk MUSS
  die folgende vollständige Bindung unverändert nennen. Bewertet wird nur
  lokale Entwicklung auf einem ARM64-Mac mit Podman-VM, Linux/ARM64-Container,
  Profil `all`, lokal erreichbarer Oberfläche und begrenzten freigegebenen
  Arbeitsverzeichnissen. / The record MUST preserve the complete binding below
  and assess only the stated local development case.

  | Bindung / Binding | Verbindlicher Wert / Required value |
  |---|---|
  | Quellrepository / Source repository | `https://github.com/hindermath/absdd-image-sandbox` |
  | Vollständiger Quellcommit / Full source commit | `69d367bb4499e2e491107815837dd6cbf1421279` |
  | Quellreferenz / Source reference | `https://github.com/hindermath/absdd-image-sandbox/commit/69d367bb4499e2e491107815837dd6cbf1421279` |
  | Lokale Image-ID / Local image ID | `sha256:9faa59f0483ecc7033a3c5d0748b9f6024a171b0222ccff5be2a9f4691fa8944` |
  | Lokaler OCI-Manifest-Digest / Local OCI manifest digest | `sha256:4518fc1dd071c7fbcaada5741ce1118577a8bf958c244ab421ea027e4a0e0200` |
  | Plattform und Profil / Platform and profile | `linux/arm64`, ARM64 macOS, Podman-VM, `all` |

- **FR-002 — Nachweisstruktur / Evidence structure:** Der Vermerk MUSS für
  jeden der neun Aspekte FR-003 bis FR-011 Anwendbarkeit (`Applicable`, `N/A`,
  `Open`) und Umsetzung (`Fulfilled`, `Partly Fulfilled`, `Not Fulfilled`,
  `Not Assessed`) getrennt führen. Pflichtfelder sind Begründung, datierte
  Quelle und Fundstelle, Kandidaten-/Plattformbezug, Nachweisgrenze, Owner,
  Reviewer, Restrisiko, nächste Aktion und Wiedervorlage. `N/A` benötigt
  Begründung und Trigger; Umsetzung bleibt dabei `Not Assessed`. Fehlende
  Pflichtnachweise werden ausdrücklich als `Open` erfasst. / Each of the nine
  aspects MUST carry separate applicability and implementation states, dated
  attributable evidence, candidate/platform binding, limits, owner, reviewer,
  risk, next action and reassessment. N/A requires rationale and trigger,
  with implementation Not Assessed; missing mandatory evidence remains Open.

| Anforderung / Requirement | Mindestinhalt des Vermerks / Required record content |
|---|---|
| **FR-003 Build** | Reproduzierbares Buildprotokoll für exakten Quellcommit, Basisimage-Pins und Profil `all` verlangen. Ein historischer Buildbericht allein schließt die Lücke nicht. / Require a reproducible build record bound to the exact source, base image pins and profile. A historical report alone does not close it. |
| **FR-004 Compose** | Versionierte Dienstkonfiguration mit nachvollziehbarem lokalem Port-Override oder gleichwertiger Konfiguration verlangen. Reproduktion genau dieses lokalen Einsatzes prüfen; keinen zusätzlichen portablen Standardbetrieb voraussetzen. / Require versioned service configuration with a documented local port override or equivalent and reproduction of this local case. |
| **FR-005 Toolchain** | Versionen und erfolgreiche kurze Funktionsprüfungen der im Profil genutzten Werkzeuge auf Linux/ARM64 verlangen. Installation oder fremde Plattformen genügen nicht. / Require versions and passing smoke checks for the tools used in the profile on Linux/ARM64; installation alone or another platform is insufficient. |
| **FR-006 OCI-Digest** | Den lokalen Manifest-Digest nachvollziehbar mit Quelle und Build verknüpfen. Image-ID, Manifest-Digest und fehlendes Quelllabel unterscheiden. Registry-Digest ist `N/A`: rein lokaler Einsatz ohne Verteilung; erneute Prüfung bei Verteilung. / Bind the local manifest digest to source and build. Distinguish image ID, manifest digest and missing source label. Registry digest is N/A for undistributed local use, reviewed on distribution. |
| **FR-007 SBOM** | Dauerhaft verfügbare, digestgebundene Software-Stückliste (SBOM: Komponentenverzeichnis) verlangen. Relevante bekannte Schwachstellen brauchen einen VEX-Status, also eine Aussage über ihre Auswirkung; unbekannter Befund ist kein Beweis für Schwachstellenfreiheit. / Require a retained digest-bound software bill of materials. Relevant known vulnerabilities require a VEX impact statement; unknown findings do not establish absence of vulnerabilities. |
| **FR-008 Secrets** | Praktischen Beleg für begrenzten Zugangsdatenzugriff und geheimnisfreie Prüfprotokolle verlangen. Diese Dokumentationsarbeit liest keine Zugangsdaten. / Require practical evidence of limited credential access and secret-free test logs. This documentary work reads no credentials. |
| **FR-009 Mounts** | Freigegebene Liste eingebundener Pfade mit Lese-/Schreibrechten sowie erlaubte und abgewiesene Schreibzugriffe im Betrieb verlangen. Eine Anzahl von Einbindungen reicht nicht. / Require an approved mount list with permissions and runtime proof of permitted and denied writes. Mount counts alone are insufficient. |
| **FR-010 Netzwerk / Network** | Zugelassene lokale Ports und erlaubte ausgehende Verbindungen (Egress) dokumentieren; praktischen Nachweis für lokalen Zugriff und Netzwerkgrenzen verlangen. HTTP 200 belegt nur die beobachtete Erreichbarkeit. / Require allowed local ports and egress, with practical local reachability and network-boundary evidence. HTTP 200 proves only observed reachability. |
| **FR-011 CI und Herkunft / CI and provenance** | Herkunft desselben Images mit Quelle, Build-Konfiguration und Artefaktbindung verlangen. Gleichwertiger lokaler Beleg darf für diesen Fall CI ersetzen. Erfolgreiche Quell-/Workflow-Prüfungen allein beweisen keine lokale Image-Herkunft. / Require provenance for the same image, source and build configuration. Equivalent local evidence may replace CI for this case; source/workflow checks alone are insufficient. |

- **FR-012 — Gültige Sperre / Valid hold:** Ein datierter, vollständiger
  Entscheidungsvermerk DARF dokumentarisch abgenommen werden, wenn er
  `Übergabe gesperrt / Handoff blocked` festhält, jeden offenen Pflichtbeleg
  einschließlich nächster zuständiger Stelle nennt und Position 8 `Blocked`
  belässt. Dokumentarische Vollständigkeit schließt technische Lücken nicht. /
  A complete dated record MAY be accepted with a documented hold, provided
  every mandatory gap and next owner is explicit and position 8 remains Blocked.

- **FR-013 — Bestätigung / Confirmation:** `Übergabe bestätigt / Handoff
  confirmed` setzt sämtliche anwendbaren Pflichtbelege für denselben
  Kandidaten und Einsatz sowie die ausdrücklich dokumentierte Entscheidung
  der zuständigen menschlichen Home-Baseline-Rolle voraus. Diese Phase erteilt
  sie nicht. Akzeptierte Restrisiken brauchen menschliche Begründung und
  Wiedervorlage; sie ersetzen keinen fehlenden Pflichtbeleg. / Confirmation
  requires all applicable mandatory evidence for the same candidate and use,
  plus the authorized human Home Baseline owner's recorded adoption decision.
  This phase grants none. Human residual-risk acceptance cannot replace
  missing mandatory evidence.

- **FR-014 — Verantwortung / Responsibility:** ABS-DD Feature 004 und seine
  zugeordneten Issues verantworten technische Folgebelege. Home Baseline
  Position 7 verantwortet die Zusammenführung und dokumentarische Prüfung;
  eine zuständige menschliche Home-Baseline-Rolle entscheidet über Übernahme
  und Restrisiken. Position 8 verantwortet spätere eigene Projektprüfungen.
  Fehlende Personenzuordnung bleibt als offen sichtbar. Wiedervorlage vor jeder
  Übergabe, spätestens 2026-12-31, sowie bei Kandidaten-/Einsatzänderung. /
  ABS-DD feature 004 owns technical follow-up; position 7 owns the documentary
  assessment; the authorized human Home Baseline role owns adoption and risk
  decisions; position 8 owns later project checks. Unassigned people remain
  visible gaps. Reassess before handoff, by 2026-12-31, and on candidate/scope change.

- **FR-015 — Grenzen / Boundaries:** AMD64, Windows/WSL2, Schulungsbetrieb,
  Release, Verteilung, Flottenrollout und Projektabnahmen sind ausgeschlossen.
  Position 5 ist historischer Kontext, Position 39 der einzige eingehende
  Serienvorgänger und beratend; die bindende Übergabe zu Position 8 bleibt
  erhalten. Technische Sandbox-Änderungen, Builds, neue Laufzeitprüfungen,
  Dienststarts/-stopps und Freigaben sind eigene Aufträge. / Exclude AMD64,
  Windows/WSL2, teaching, release, distribution, fleet rollout and project
  acceptance. Position 5 is historical, position 39 the sole incoming series
  predecessor and advisory, and the position 8 dependency binding. Sandbox
  changes, builds, new runtime tests, service operations and approvals need
  separate authority.

### Verfassungs- und Governance-Anforderungen / Constitution and governance requirements

**CR-001 — Umgebung und Sprache / Environment and language:** Die
Constitution-Zeile `container-images/absdd-image-sandbox` ist technischer
Kontext: Python-Hilfen sowie Bash-/PowerShell-Automation für Compose.
Feature 033 erstellt Markdown-Dokumentation, keine Programmlogik.
MSL-Sprachwahl, neue Shell-Varianten, Cmdlet, Manpage und Dry-Run-Parität sind
für diese Änderung `N/A`; es entsteht kein Skript. Python ist speichersicher
laut Allow-list; dies bestätigt weder Shell- noch native Laufzeitgrenzen.
Registry-Buildbefehle sind Kontext und keine Ausführungsfreigabe.

*The ABS-DD registry row supplies technical context. This feature authors
Markdown and no code or script. Language selection, script variants, Cmdlet,
man page and dry-run parity are N/A for this change; revisit if code is added.
Python is allow-listed as memory-safe, without proving shell/native boundaries.
Registry build commands grant no execution authority.*

**CR-002 — Sicherheitsanwendbarkeit / Security applicability:** Die Bewertung
MUSS die folgende Matrix im Entscheidungsvermerk nachvollziehbar führen.
Anwendbarkeit ist kein bestandener Standardnachweis. Unbekannt bleibt `Open`.
Für offene Punkte gelten Owner und Termin aus FR-014.

| Standard / Standard | Einordnung für diesen Auftrag / Disposition for this assignment |
|---|---|
| NIST SSDF, CWE Top 25; ISO 27001/27002 A.8.27/A.8.28 | `Applicable`: sichere Entwicklung und Architektur als Prüfbasis für die Sandbox; keine Zertifizierungsbehauptung. / Secure development and architecture review basis, without certification claims. |
| OWASP ASVS | `Applicable`, Prüfziel Level 2 für die lokale HTTP-Oberfläche mit Zugriff auf Entwicklungsdaten und Werkzeuge. Authentifizierung, Autorisierung, Eingaben, Konfiguration und Logging abgrenzen; tatsächliche Verifikation bleibt `Open`. / Level 2 review target for the local data/tool-bearing HTTP interface; define auth, input, configuration and logging scope; verification remains Open. |
| SBOM, VEX, SLSA | SBOM `Applicable` nach FR-007; VEX-Anwendbarkeit bis zur Bewertung relevanter Schwachstellen `Open`; SLSA-Herkunft als Sollmodell `Applicable` nach FR-011, kein erreichter SLSA-Level behauptet. / Require SBOM; VEX applicability remains Open pending vulnerability assessment; provenance is a SLSA target without a claimed level. |
| AI-SBOM | `N/A`: KI dient hier als Entwicklungswerkzeug, keine ausgelieferte KI-Produktkomponente im bewerteten Einsatz. Bei Modell-/Inferenz-/Datensatzkomponenten im Produkt erneut prüfen. / AI is development tooling in this use; reassess for product model, inference or dataset components. |
| STRIDE/CIA, CAPEC, Zero Trust | `Applicable` für die Bewertung von Host–VM–Container, eingebundenen Dateien und HTTP-/Egress-Grenzen. STRIDE ordnet Bedrohungen, CIA Schutzbedarf, CAPEC relevante Angriffswege; Zero Trust verlangt begründeten Zugriff statt Vertrauen allein auf lokale Netze. Nachweise bleiben zu prüfen. / Review threats, asset protection needs, attack patterns and explicit access across those boundaries; evidence remains to assess. |
| OWASP SAMM; Cheat Sheet Series, Proactive Controls | `Applicable` als Verbesserungskontext für den langlebigen Workspace bzw. sichere Kontrollreferenzen; kein neuer Reifegrad- oder Kontrollpass. / Process improvement and secure-control references; no new maturity or control pass. |
| OpenSSF Scorecard | `Applicable` als ergänzender Kontext für die öffentliche ABS-DD-Quelle und kritische Abhängigkeiten. Keine neue Abfrage; fehlende aktuelle Bewertung `Open`. / Supporting source/dependency posture context; no new query, missing current assessment stays Open. |
| BSI C3A und C5 | `N/A` für den rein lokalen Containerfall ohne betriebenen Cloud-Produktdienst, Hosting oder Provider-Deployment. Repository-/KI-Werkzeuge sind Entwicklungsinfrastruktur. Ein neuer Cloud-/Provider-Betriebsumfang löst Neubewertung aus; keine Aussage über dessen Anbieter-Assurance. / N/A for the local case; development infrastructure does not establish provider assurance. Reassess for cloud/provider operation. |
| DS-GVO, NIS2, CRA, EU AI Act, DORA | Getrennt nach Beispielprodukt, Entwicklungswerkzeugen und Organisation dokumentieren. Neues Beispielprodukt/Marktbereitstellung in diesem Auftrag `N/A`, da nur lokale Bewertung. Tatsächliche Datenverarbeitung, KI-Werkzeugrollen, Organisations- und Vertragskontext `Open`; keine pauschale Ausbildungs- oder AI-SBOM-Ausnahme. Home-Baseline-Security-Owner klärt Rollen, Land, datierte Rechtsquelle, direkte/vertragliche Pflichten und Anwendungszeitpunkt bis Wiedervorlage. / Assess product, tools and organisation separately. No new product/market delivery here; unknown data, tool, legal and contractual context stays Open, with owner and dated follow-up. |

**CR-003 — Sicherheitsdokumentation / Security documentation:** Der Vermerk
MUSS die Gates `baseline`, `delta`, `closure`, `image-impact` aus dem
[Evidence-Vertrag](../../docs/security/secure-development/README.md) zuordnen;
`development` benötigt eine Betriebsanleitung (Runbook) oder begründetes
`N/A`. Eine fehlende Anleitung ist kein stillschweigendes `N/A`.
ABS-DD bleibt Owner seiner technischen Dokumente unter `docs/security/`:
Bedrohungsmodell mit STRIDE/CIA und relevanten CAPEC-Verweisen, S-ADRs unter
`adr/`, arc42 Abschnitt 8, Security Checklist, Dependency Audit und
Security Quality Scenarios. Die Standarddateien `asvs-verification.md`,
`supply-chain-evidence.md`, `zero-trust-applicability.md`, `samm-assessment.md`,
`cloud-autonomy-applicability.md`, `cloud-compliance-assurance.md` und
`regulatory-applicability.md` werden referenziert oder als fehlend erfasst;
abweichende Pfade brauchen eine Begründung und Indexverknüpfung.
Neue Architektur-/ADR-/S-ADR-Implementierung ist hier `N/A`, da keine
Architektur verändert wird. Bestehende Grenzen und Qualitätsrisiken werden
bewertet; fehlende Architekturbelege bleiben ABS-DD-Folgearbeit.

*Map the shared baseline, delta, closure and image-impact gates. Development
needs an operations guide or justified N/A. ABS-DD owns its technical security
documents at the named default paths; link available evidence or record gaps.
Alternative paths require rationale and index linkage. No architecture is
changed and no new architecture decision is implemented here. Missing technical
security/architecture evidence remains ABS-DD follow-up.*

**CR-004 — Zugänglichkeit / Accessibility:** Die Dokumentation MUSS Deutsch
zuerst und gleichwertiges Englisch danach, etwa B2, klare Überschriften,
beschreibende Links und vollständige Textaussagen zu Zuständen und Abhängigkeiten
bieten. Prüfbasis: `Programmierung #include<everyone>` und anwendbare WCAG 2.2 AA,
insbesondere 1.3.1 Struktur, 1.3.2 Reihenfolge, 1.4.1 keine Farbabstützung,
2.4.4 Linkzweck und 2.4.6 Überschriften. Tastatur-/Screenreader-/Braille-Nutzung
und Sprachmarkierung im jeweiligen Renderer bleiben als praktische
Nachweisgrenzen sichtbar. Keine Produkt-A11Y-Abnahme aus Markdown ableiten.
Didaktische Codekommentare sind `N/A`, da keine Logik entsteht; neue Logik ist
Trigger. Featurelokale Textprüfung genügt für diesen Dokumentationsumfang;
keine Änderung unter `docs/accessibility/` in dieser Phase.

*Use German first and equivalent English second at about B2, structured
headings, descriptive links and text-first decisions. Review the listed WCAG
criteria. Practical keyboard and assistive-technology checks and renderer
language support remain explicit evidence limits, separate from product
accessibility acceptance. No code comments apply because no logic is added.*

**CR-005 — Dokumentationsauswirkung / Documentation impact:** Genau eine
Entscheidung: `UpdateRequired`. Betroffen sind technische Maintainer und
Reviewer sowie die Feature-Dokumentationsfamilie. Leserpfad:
Lastenheft → diese Spezifikation → spätere lokale Bewertung → offene Belege
und zuständige Stelle. Kanonische Anforderung ist das akzeptierte Lastenheft,
Owner Home Baseline; technische Wahrheit bleibt bei ABS-DD. Dokumentklasse:
Feature-Spezifikation/Entscheidungsvorbereitung, DE/EN im selben Dokument,
Distributionsklasse `sourceOnly`, kein Home Sync. Navigation erfolgt durch
lokale beschreibende Links; keine globale Navigationsänderung. Belegbasis sind
die unten gebundenen Quellen und ausschließlich der lokale ARM64-Fall.
Wiedervorlage bei Kandidaten-, Umfangs- oder Belegänderung. Statistik,
gemeinsame Agentenregeln und Vorlagen werden in dieser Phase nicht verändert.
Die fünf Agentenflächen und `.specify/memory/constitution.md` benötigen hier
keine Paritätsänderung, da keine gemeinsame Regel geändert wird.

*The single documentation-impact decision is UpdateRequired for feature-local
documentation, owned by Home Baseline, with technical truth owned by ABS-DD.
The reader path runs from accepted intake through specification and later
assessment to gaps and owners. Use inline DE/EN, sourceOnly distribution and
no Home sync or global navigation change. Reassess on candidate, scope or
evidence change. This phase changes no statistics, shared agent rules or templates.*

**CR-006 — Autonomer Umfang / Autonomous scope:** `LocalImplementation` folgt
dem ausdrücklichen Phasenauftrag. Der Coordinator hat Feature-Hook und
`.specify/feature.json` bereits gesetzt. Diese Phase erstellt nur `spec.md`,
führt keine weiteren Phasen oder optionalen Commit-Hooks aus und ändert weder
Git-Index noch Run State, Main, Intake, Serie, Review oder Statistik.
Kein Commit, Push, Fetch, Netzwerk-/Podman-Schreiben, Credential-Zugriff,
Dienstbetrieb oder Baseline-Freigabe. Veränderte akzeptierte Quellen,
Abbruchwunsch oder unpassende Phasenidentität sperren die Arbeit bis zur
Koordination; `PausedByUser` braucht ausdrücklich Resume. Nach Unterbrechung
Quelle, Autorität und Payload neu prüfen. Mutable Validierungstokens und
Causal Closeout sind für diese reine Spezifikationsphase `N/A`:
keine Token-/Delivery-Änderung und kein Feature-Abschluss.

*The explicit phase instruction authorizes one local specification. The
coordinator already ran the feature hook. Preserve all protected state and
perform no further phase or operational/delivery action. Drift, stop or identity
mismatch requires coordination; deliberate pause requires explicit resume.
Revalidate after interruption. No mutable token, delivery-semantic change or
feature closeout applies to this specification-only phase.*

Anwendbare installierte Presets sind Security, Secure Development Assurance,
Architecture, iSAQB Architecture, A11Y, Cross Platform, Agent Parity, Model
Routing, Intake Authoring/Review/Sequencing und Autonomous Run Governance.
Parallel Autonomous bleibt ohne Kampagnenausführung; Project Statistics bleibt
ohne Messung/Schreiben. Installation verleiht keine zusätzliche Autorität.

*The installed governance presets apply to their documentary concerns;
parallel execution and statistics collection are not activated by this phase.
Installation grants no additional authority.*

### Kerndaten und Entscheidungsregeln / Key entities and decision rules

- **Kandidat / Candidate:** feste Quelle, Image-ID, Manifest-Digest, Plattform
  und Profil aus FR-001. Ein Digest identifiziert ein OCI-Manifest; er allein
  beweist keine Quellherkunft. / A digest identifies an OCI manifest without
  proving source provenance.
- **Nachweis / Evidence:** datierter, zugeordneter Beleg mit Reichweite und
  Lücke nach FR-002. / Dated attributable evidence with explicit coverage and gap.
- **Entscheidungsvermerk / Decision record:** lokale spätere Bewertung in
  `baseline-assessment.md` mit Datum, neun Aspekten und Entscheidung oder Sperre;
  sie ist das Feature-Ziel, kein hier bereits erstellter Laufzeitnachweis. /
  The later local assessment is the feature deliverable, not runtime proof
  produced by this specification.
- **Übergabe / Handoff:** dokumentierte Verknüpfung zu Position 8;
  `Blocked` bedeutet, dass der vorgesehene Folgeeinsatz noch nicht freigegeben
  ist. / A recorded link to position 8; Blocked means its intended next use
  has not been approved.

Textregel: Vollständige Dokumentation mit offenen technischen Belegen ergibt
eine gültige **dokumentarische Sperre**. Erst vollständige anwendbare
Pflichtbelege und eine ausdrückliche menschliche Übernahmeentscheidung für
denselben Einsatz erlauben eine bestätigte Übergabe. Position 8 bleibt bis
dahin `Blocked`. Diese Spezifikation ändert keinen Serienstatus. Ein zusätzliches
Diagramm entfällt, da diese kurze Entscheidungsregel textlich vollständig ist.

*Complete documentation with open technical evidence yields a valid documented
hold. Only complete applicable mandatory evidence plus an explicit human
adoption decision for the same use permits confirmed handoff. Until then,
position 8 stays Blocked. This specification changes no series state. The short
decision rule is fully textual and needs no additional diagram.*

## Erfolgskriterien / Success criteria

### Messbare Ergebnisse / Measurable outcomes

- **SC-001:** Eine prüfende Person findet die vollständige Kandidatenbindung,
  den Einsatz und alle Ausschlüsse im Vermerk ohne externe Abfrage. / A reviewer
  can find the complete candidate binding, scope and exclusions without querying
  external systems.
- **SC-002:** Alle neun Pflichtaspekte besitzen die Felder aus FR-002; es gibt
  keine unbegründeten Leerstellen oder pauschalen Plattformübertragungen. /
  All nine aspects have every required field, without unexplained gaps or
  cross-platform inference.
- **SC-003:** Jeder offene Pflichtbeleg hat eine zuständige Rolle, nächste
  Aktion und Wiedervorlage; kein offener Pflichtbeleg erlaubt die Übergabe. /
  Every mandatory gap has an owner, next action and reassessment; none permits
  handoff while open.
- **SC-004:** Entscheidung und nächste sichere Aktion sind in beiden Sprachen
  aus dem Text bestimmbar. Technische Freigabe und dokumentarischer Abschluss
  sind getrennt erkennbar. / Both languages make the decision and safe next
  action clear, distinguishing documentary completion from technical approval.

### Abnahmetests / Acceptance tests

Die folgenden Tests prüfen Dokumentinhalt; sie führen keine technischen
Versuche aus. Die spätere Dokumentenabnahme bestätigt die fachliche
Vollständigkeit, keine Baseline. / These tests inspect document content and
run no technical experiments. Documentary acceptance grants no baseline approval.

| ID | Fall und erwartetes Ergebnis / Case and expected outcome |
|---|---|
| **AC-001** | Quelle und Vermerk vergleichen: vollständiger Commit, Image-ID, Manifest-Digest, ARM64/Podman und `all` stimmen exakt; kein Ersatz durch `159de81` oder `latest`. / Compare source and record: exact binding and scope match, without candidate substitution. |
| **AC-002** | Jede Zeile FR-003–FR-011 einzeln lesen: Mindestbeleg, zwei Statusachsen, Grenze und sämtliche FR-002-Felder sind vorhanden; nicht verfügbare Belege sind `Open`. / Inspect all nine rows for their minimum evidence, both status axes, limits and metadata; unavailable evidence stays Open. |
| **AC-003** | Mindestens ein Pflichtbeleg fehlt: vollständiger Vermerk darf dokumentarisch angenommen werden, Übergabe bleibt gesperrt und Position 8 `Blocked`. / With any mandatory gap, documentary acceptance may pass while handoff and position 8 stay blocked. |
| **AC-004** | Alle Pflichtbelege liegen hypothetisch vor, die menschliche Übernahmeentscheidung fehlt: weiterhin `Blocked`. Erst beide Bedingungen für denselben Einsatz ermöglichen Bestätigung; keine automatische Freigabe. / Evidence alone cannot confirm handoff without the authorized human decision for the same use. |
| **AC-005** | Laufzeitbeobachtung und historische Matrix vergleichen: Datierung und unterschiedliche Reichweite bleiben sichtbar; `healthy`, HTTP 200, gespeicherte Rechte oder CI werden nicht als Herkunfts-/Durchsetzungsbeweis ausgegeben. / Compare dated observations without upgrading health, HTTP, stored settings or CI into provenance/enforcement proof. |
| **AC-006** | AMD64-/Windows-/Schulungs-/Projektbeleg oder Kandidatenwechsel als Gegenbeispiel lesen: keine Übertragung auf diesen Einsatz; neue Bewertung bzw. separater Auftrag wird verlangt. Positionen 5, 39 und 8 behalten ihre Rollen. / Foreign scope or changed candidate cannot substitute; ordering roles and separate authority remain intact. |
| **AC-007** | Sicherheitsmatrix und Dokumentverweise prüfen: Anwendbarkeit, begründetes `N/A`, offene regulatorische Kontexte und technische Zuständigkeit sind sichtbar; fehlende Dokumente gelten nicht als geprüft. / Check security applicability, justified N/A, regulatory unknowns and ownership; missing documents never count as verified. |
| **AC-008** | Deutsch und Englisch als linearen Text lesen: Zweck, Begriffe, Zustände, Abhängigkeit, Owner und nächste Aktion sind gleichwertig verständlich; Überschriften und Linkzwecke sind klar. Praktische Hilfsmittel-/Produktabnahme bleibt offen. / Read both language tracks linearly for equivalent meaning and clear navigation; practical assistive-tool/product acceptance remains separate. |

## Annahmen, Quellen und Nachweisgrenzen / Assumptions, sources and evidence limits

Zielgruppe sind Home-Baseline-/ABS-DD-Maintainer und technische Reviewer mit
Grundwissen zu Git-Commits, Containern und Dateirechten. Spec Kit strukturiert
Anforderungen in Phasen; Vorerfahrung wird nicht vorausgesetzt. Lernende
können die Entscheidung lesen, erhalten hier aber keine Betriebsanleitung.
Eine Baseline ist erst die ausdrücklich bestätigte Referenz für einen Einsatz.

*Readers are technical maintainers and reviewers with basic Git, container and
file-permission knowledge. Spec Kit structures requirements into phases; prior
experience is not required. Learners may read the decision, but this is no setup
guide. A baseline is an explicitly approved reference for a specific use.*

| Quelle / Source | Gebundene Aussage und Grenze / Bound statement and limit |
|---|---|
| [Akzeptiertes Lastenheft](../../Lastenheft_Secure-Development-Container-Hardening.md) | Normalisierter SHA-256 `679f80febaeb0e1eeec74935b1635f9793e1b732a3b1d69ae432775a3ba315d7`; verbindlicher Umfang und Specify-Prompt. / Binding scope and Specify prompt. |
| [Akzeptierter Review](../secure-development-container-hardening-intake-review/intake-review-result.json) | SHA-256 `fabf9e850c2b30df367c40a936dfc67372632c108ed1311c464df6c94024e258`; Auftrag `Ready`, Übernahme `Open`, Übergabe `Blocked`. / Assignment ready, adoption open, handoff blocked. |
| [Serienmanifest](../../requirements/intakes/series/home-baseline-delivery/manifest.json) | SHA-256 `f206e585eb1c4cfec23e4e512ff579d16b39e6c03d1137e28e6252821ffdc3e7`; Reihenfolge und bindende Abhängigkeit zu Position 8. / Ordering and binding dependency to position 8. |
| [Historische Evidence-Matrix vom 5. Dezember](../../docs/security/secure-development/2026-12-05-absdd-level2-baseline-handoff/evidence-matrix.md) | Historischer Build-/Sitzungskontext und offene Pflichtbelege; weder erneuter Build noch aktuelle Live-Prüfung. Engere Kriterien des akzeptierten Intakes haben Vorrang. / Historical build/session context, not a new build or current runtime check; accepted local-scope criteria govern. |
| [Bereitgestellte lokale Beobachtung vom 6. Dezember](evidence/runtime-observation.json) | Meldet `running`, `healthy`, HTTP 200 lokal, Nutzer `adedev`, nicht privilegiert, `noNewPrivileges=true`, Root-Dateisystem schreibbar, 13 RW-/1 RO-Bind-Mounts, deklarierte Ports nur Loopback, Quelllabel fehlt. Dies sind gelesene Befunde, keine in dieser Phase neu ausgeführten Tests; Quellbindung, effektive Zugriffs-/Mount-/Egress-Grenzen bleiben offen. / Supplied observations only, without new tests here; provenance and enforcement remain open. |

Die ältere Review-Aussage zum gestoppten Container und die jüngere
Beobachtung bleiben mit ihrem jeweiligen Zeitpunkt lesbar. Die jüngere
Beobachtung überschreibt weder historische Evidence noch bestätigt sie einen
heutigen Laufzustand. Der August-Nachweis bleibt historisch; HOSK/GWDG ist
externer Vergleich und keine lokale Evidence. Der neuere ABS-DD-Commit
`159de81` mit geänderten .NET-Basisimage-Pins ist außerhalb der Bindung.

*Keep the earlier stopped-container statement and the newer supplied observation
dated separately. The latter neither rewrites history nor establishes a new
live check. August evidence remains historical; HOSK/GWDG is comparison only.
The newer ABS-DD commit is outside the pinned candidate.*

## Phasenabschluss und nächste Grenze / Phase completion and next boundary

Specify ist vollständig, wenn diese eine Spezifikation die akzeptierte
Eingabe, Pflichtanforderungen, testbaren Abnahmefälle und Entscheidungsgrenzen
vollständig abbildet. Der normalisierte Payload-Hash und das Phasenergebnis
folgen `autonomous-phase-result-template.json`. Dieses `Completed` bezeichnet
nur die dokumentarische Specify-Aufgabe; technische Belege bleiben offen und
Position 8 `Blocked`. Nächste sichere Aktion ist die Prüfung dieses Dokuments
im vom Coordinator gesteuerten Lauf. Diese Phase startet sie nicht.
Ein vollständiger Feature-Abschlussbericht entsteht erst nach Abschluss des
gesamten Features, nicht durch diesen einzelnen Specify-Aufruf.

*Specify completes when this single specification covers the accepted input,
requirements, acceptance cases and boundaries. The normalized payload hash and
phase result use the installed result template. Completed covers only this
documentary task; technical evidence remains open and position 8 Blocked.
The safe next action is review within the coordinator-controlled run, without
starting it here. A full feature completion report belongs to feature closeout.*
