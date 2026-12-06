# Anforderungsqualität: ARM64-Baseline / Requirements quality: ARM64 baseline

**Zweck / Purpose:** Vollständigkeit, Klarheit und Prüfbarkeit der Anforderungen bewerten; keine technische Abnahme. / Assess requirement completeness, clarity and verifiability; no technical acceptance.
**Erstellt / Created:** 2026-12-06
**Feature:** [Spezifikation / Specification](../spec.md), Position 7, `033-absdd-arm64-baseline`.
**Leser / Readers:** Technische Maintainer und Reviewer vor der Planung. / Technical maintainers and reviewers before planning.

## Quellen und Prüfgrenze / Sources and review boundary

Grundlage sind [akzeptiertes Lastenheft / accepted intake](../../../Lastenheft_Secure-Development-Container-Hardening.md), [Klärungsrecord / clarification record](../clarification.md) und [Phasenvertrag / phase contract](../autonomous-run-state.json). Alle fünf im Vertrag akzeptierten Artefakte stimmen nach strikter UTF-8-Dekodierung, Entfernung eines führenden BOM und LF-Zeilenendennormalisierung mit ihren SHA-256-Werten überein.
*The accepted intake, clarification and phase contract govern this review. All five accepted artifact hashes match after strict UTF-8 decoding, removal of one leading BOM and LF normalization.*

`[x]` bedeutet: Die Anforderung ist ausreichend beschrieben. Es bedeutet keinen bestandenen Laufzeit- oder Sicherheitsnachweis. Ein **Hold** ist eine dokumentierte Übergabesperre; eine **Baseline** ist eine ausdrücklich bestätigte Referenz für einen Einsatz.
*A checked item means the requirement is adequately written, without runtime or security approval. Hold means a documented handoff block; baseline means an explicitly confirmed reference for a particular use.*

## Vollständigkeit und Klarheit / Completeness and clarity

- [x] CHK001 Ist der einzelne lokale ARM64-Mac-/Podman-VM-/Linux-ARM64-Fall mit Profil `all`, lokaler Oberfläche und begrenzten Arbeitsverzeichnissen eindeutig? / Is the single local ARM64/Podman case and its scope explicit? [Klarheit / Clarity; Spec FR-001; Intake „Einsatz und Referenzkandidat“]
- [x] CHK002 Ist der einzige Kandidat mit vollständigem Quellcommit, Image-ID und Manifest-Digest unverändert gebunden, ohne Ersatz durch `159de81`, andere Profile oder Digests? / Is the sole candidate bound exactly, excluding substitutions? [Konsistenz / Consistency; Spec FR-001, Grenzfälle; Clarification „Bereits entschieden“]
- [x] CHK003 Sind Anwendbarkeit und Umsetzung als getrennte Statusachsen samt Begründung, Datum, Fundstelle, Kandidaten-/Plattformbezug und Nachweisgrenze definiert? / Are separate applicability and implementation states and evidence metadata defined? [Vollständigkeit / Completeness; Spec FR-002; Clarification „Belege und operative Entscheidung“]
- [x] CHK004 Sind Owner, Reviewer, Restrisiko, nächste Aktion und Wiedervorlage je Lücke vorgeschrieben; bleiben fehlende Personen sichtbar? / Are gap ownership, review, risk, action and reassessment required, with unassigned people visible? [Vollständigkeit / Completeness; Spec FR-002/014; SC-003]

## Neun Nachweisbereiche / Nine evidence boundaries

- [x] CHK005 Ist der Build-Mindestbeleg reproduzierbar und an exakten Commit, Basisimage-Pins und Profil gebunden; reicht Historie ausdrücklich nicht? / Does build evidence require exact-source reproducibility beyond historical reports? [Prüfbarkeit / Measurability; Spec FR-003; Intake Pflichtbelege: Build]
- [x] CHK006 Ist Compose als versionierte lokale Konfiguration mit Port-Override oder gleichwertiger Lösung definiert, ohne zusätzlichen portablen Standardbetrieb? / Is the local versioned Compose configuration defined without an extra portability requirement? [Klarheit / Clarity; Spec FR-004; Intake Pflichtbelege: Compose]
- [x] CHK007 Verlangt die Toolchain-Anforderung Versionen und erfolgreiche kurze Funktionsprüfungen auf Linux/ARM64 statt Installation oder fremder Plattformbelege? / Does toolchain evidence require versions and passing Linux/ARM64 smoke checks beyond installation? [Abdeckung / Coverage; Spec FR-005; Intake Pflichtbelege: Toolchain]
- [x] CHK008 Sind Image-ID, lokaler OCI-Manifest-Digest und fehlendes Quelllabel getrennt; bleiben Quell-/Buildbindung offen und Registry-Digest begründet `N/A` mit Verteilung als Trigger? / Are identity, provenance gap and the distribution-triggered registry exception distinct? [Klarheit / Clarity; Spec FR-006; Clarification „Bereits entschieden“]
- [x] CHK009 Ist SBOM als dauerhaft verfügbare, digestgebundene Software-Stückliste erklärt; ist VEX für relevante bekannte Schwachstellen vorgesehen, ohne Schwachstellenfreiheit zu unterstellen? / Are retained digest-bound component inventory and conditional vulnerability-impact statements defined without a clean-bill claim? [Vollständigkeit / Completeness; Spec FR-007; CR-002]
- [x] CHK010 Sind praktische Belege für begrenzten Zugangsdatenzugriff und geheimnisfreie Protokolle verlangt, während die Dokumentationsphase keine Zugangsdaten liest? / Are credential limits and secret-free logs required while documentary work excludes credential access? [Konsistenz / Consistency; Spec FR-008; Intake Pflichtbelege: Secrets]
- [x] CHK011 Sind freigegebene Mount-Pfade, Rechte und erlaubte sowie abgewiesene Schreibzugriffe gefordert; sind bloße Anzahlen unzureichend? / Are approved mounted paths, permissions and allowed/denied writes required beyond counts? [Prüfbarkeit / Measurability; Spec FR-009; Intake Pflichtbelege: Mounts]
- [x] CHK012 Sind lokale Ports, Egress (ausgehende Verbindungen) und praktische Netzwerkgrenzen beschrieben; bleibt HTTP 200 auf beobachtete Erreichbarkeit begrenzt? / Are ports, outgoing connections and practical boundaries required, with HTTP 200 limited to reachability? [Klarheit / Clarity; Spec FR-010; Clarification „Belege und operative Entscheidung“]
- [x] CHK013 Verlangt Herkunft dasselbe Image, Quelle und Build-Konfiguration; darf gleichwertige lokale Evidence CI ersetzen, ohne Quellchecks als Herkunftsbeweis auszugeben? / Does provenance bind the same image and allow equivalent local evidence without treating source checks as proof? [Konsistenz / Consistency; Spec FR-011; Intake Pflichtbelege: CI und Herkunft]

## Entscheidungszweige und Grenzfälle / Decision branches and edge cases

- [x] CHK014 Ist der Hold-Zweig dokumentarisch abnehmbar, sofern jeder offene Pflichtbeleg und seine nächste zuständige Stelle genannt sind? / Is documentary acceptance with a complete hold explicitly permitted? [Abdeckung / Coverage; Spec FR-012; AC-003; Intake Entscheidung 1]
- [x] CHK015 Erfordert der positive Zweig alle anwendbaren Pflichtbelege für denselben Einsatz plus ausdrückliche menschliche Übernahmeentscheidung; ersetzt Restrisikoakzeptanz keinen Pflichtbeleg? / Does confirmation require complete applicable evidence and an explicit human decision, without risk acceptance replacing evidence? [Abdeckung / Coverage; Spec FR-013; AC-004; Intake Entscheidung 2]
- [x] CHK016 Bleibt Position 8 bei fehlendem Pflichtbeleg oder fehlender Entscheidung `Blocked`, mit separaten Projektprüfungen und Freigaben? / Does position 8 remain Blocked until both conditions hold, with separate project checks and approvals? [Konsistenz / Consistency; Spec US-003, FR-012–015; Clarification „Belege und operative Entscheidung“]
- [x] CHK017 Sind technische Folgebelege ABS-DD Feature 004, Zusammenführung Position 7 und Übernahme der zuständigen menschlichen Rolle zugeordnet; ist Wiedervorlage vor Übergabe, spätestens 2026-12-31 und bei Änderungen festgelegt? / Are responsibilities and reassessment deadlines explicit? [Vollständigkeit / Completeness; Spec FR-014; Clarification „Belege und operative Entscheidung“]
- [x] CHK018 Sind fremde Plattformen, Schulung, Release, Verteilung, Rollout, technische Änderungen, neue Tests, Dienstbetrieb und Freigaben ausgeschlossen; bleiben Position 5 historisch und Position 39 alleiniger beratender Vorgänger? / Are exclusions and predecessor roles explicit? [Abdeckung / Coverage; Spec FR-015; AC-006; Intake Entscheidung 3]
- [x] CHK019 Sind fehlende, flüchtige oder widersprüchliche Belege als Lücken geregelt; bleiben ältere Berichte und die bereitgestellte Beobachtung datiert statt gegenseitig überschrieben? / Are missing or conflicting records handled as gaps with dated evidence kept distinct? [Grenzfälle / Edge cases; Spec Grenzfälle, Quellen, AC-005; Clarification „Belege und operative Entscheidung“]
- [x] CHK020 Sind SC-001–004 und AC-001–008 objektiv auf Dokumentinhalt bezogen, einschließlich Hold, hypothetischer Bestätigung und fehlender menschlicher Entscheidung? / Are success and acceptance criteria measurable as document requirements across both decision branches? [Prüfbarkeit / Measurability; Spec Erfolgskriterien; Clarification „Abdeckung und Phasengate“]

## Sicherheit, Sprache und Zugänglichkeit / Security, language and accessibility

- [x] CHK021 Sind Sicherheitsstandards, ASVS-Ziel Level 2, Supply-Chain-/Dokumentgates, begründete `N/A` und offene regulatorische Kontexte benannt, ohne einen Standardpass zu behaupten? / Are standards, ASVS Level 2 target, evidence gates, justified exceptions and regulatory unknowns explicit without claiming compliance? [Vollständigkeit / Completeness; Spec CR-001–003; AC-007]
- [x] CHK022 Sind Deutsch zuerst, gleichwertiges Englisch danach, etwa B2, erklärte Begriffe, klare Überschriften, Linkzwecke und vollständige Textzustände gefordert? / Are German-first equivalent English, B2 language, terms, structure and text-first states required? [Klarheit / Clarity; Spec CR-004/005; AC-008; Clarification „Abdeckung und Phasengate“]
- [x] CHK023 Sind anwendbare WCAG 2.2 AA Kriterien und `Programmierung #include<everyone>` benannt; bleiben Tastatur-, Screenreader-, Braille-, Renderer- und Produktnachweise getrennt offen? / Are accessibility criteria named with practical assistive-tool and product evidence limits explicit? [Abdeckung / Coverage; Spec CR-004; AC-008]
- [x] CHK024 Sind Leserpfad, Quelle, Owner, Dokumentklasse, DE/EN-Partner, `sourceOnly`, fehlender Home-Sync-Bedarf und Änderungs-Trigger eindeutig beschrieben? / Are the reader path, ownership, document class, language pairing, distribution and reassessment triggers defined? [Vollständigkeit / Completeness; Spec CR-005]

## Ergebnis und Grenzen / Outcome and limits

24 von 24 Qualitätspunkten erfüllt; keine materielle Anforderungslücke gefunden. Keine offene Planungsfrage im Klärungsrecord. Die gelesene lokale Beobachtung belegt weder Quellherkunft noch wirksame Zugriffs-, Mount- oder Egress-Grenzen; keine Plattformübertragung. Technische Abnahme und Übernahme bleiben offen, Position 8 bleibt `Blocked`.
*All 24 requirement-quality items are satisfied; no material requirement gap or unresolved planning question was found. The supplied observation proves neither provenance nor boundary enforcement; no cross-platform inference. Technical acceptance and adoption remain open; position 8 remains Blocked.*

Dokumentationsauswirkung: `UpdateRequired`, nur diese featurelokale Checkliste. Ein Diagramm entfällt, da die Entscheidungszweige vollständig als Text vorliegen. Eine Checklist-Aufgabe abgeschlossen; keine Folgephase oder optionalen Commit-Hooks gestartet. `Completed` bezeichnet ausschließlich diese Anforderungenprüfung.
*Documentation impact: UpdateRequired, limited to this feature-local checklist. Complete textual decision branches need no diagram. One checklist task completed; no next phase or optional commit hook started. Completed covers only this requirements review.*
