# Aufgaben: ARM64-Baseline bewerten / Tasks: Assess ARM64 baseline

**Datum / Date:** 2026-12-06 · Feature 033, Position 7 · `LocalImplementation`.
Eingaben: [Spec](spec.md), [Plan](plan.md), [akzeptierte Planprüfung](plan-review.md), [Phasenvertrag](autonomous-run-state.json) und [Gate-Anforderungen](autonomous-run-gate-requirements.json).
*Inputs are the accepted specification, plan, plan review, phase contract and gate requirements.*

Diese Phase erstellt nur diese Aufgabenliste. Die sechs offenen Aufgaben sind spätere dokumentarische Umsetzung, keine bereits erbrachten technischen Nachweise. Haupt-Payload: `specs/033-absdd-arm64-baseline/baseline-assessment.md`; ergänzend `specs/033-absdd-arm64-baseline/decision-draft.md`. Weitere Evidence-Dateien werden nicht neu erzeugt.
*This phase only authors the task list. Six pending tasks describe later documentary work. The main payload is baseline-assessment.md, supported by decision-draft.md; no additional evidence files are created.*

Alle folgenden Dateinamen ohne Präfix liegen in `specs/033-absdd-arm64-baseline/`. H bezeichnet die [historische Matrix vom 2026-12-05](../../docs/security/secure-development/2026-12-05-absdd-level2-baseline-handoff/evidence-matrix.md); O die [bereitgestellte lokale Beobachtung vom 2026-12-06](evidence/runtime-observation.json). O ist eine frühere Live-Inspektion, kein neuer Laufzeittest dieser Phase.
*Unprefixed filenames below are feature-relative. H is the historical matrix and O the supplied dated local observation, not a new runtime test performed here.*

## US1 / US-001: Entscheidung vorbereiten / Prepare a decision (P1)

- [x] T001 [US1] Binde in `baseline-assessment.md` das [reviewte Intake](../../Lastenheft_Secure-Development-Container-Hardening.md), [Review-Ergebnis](../secure-development-container-hardening-intake-review/intake-review-result.json), akzeptierte Hashes, H und die datierte Live-Inspektion O an genau den Quell-/Imagekandidaten unten; trenne Historie und Beobachtung ohne neue Abfrage. / Bind reviewed intake, accepted hashes and dated source observations to the sole candidate, without a new inspection. FR-001/015; AC-001/005/006; Evidence: H, O, `spec.md`, `autonomous-run-state.json`.
- [x] T002 [US1] Bewerte in `baseline-assessment.md` alle neun Aspekte Build, Compose, Toolchain, OCI-Digest, SBOM, Secrets, Mounts, Netzwerk und CI/Herkunft für den lokalen Umfang; erfasse getrennte Anwendbarkeit, Umsetzung und Belegstatus sowie alle FR-002-Felder und konkrete offene Pflichtbelege gemäß Inventar unten. / Assess all nine local-scope aspects with separate status axes, complete metadata and concrete pending proof. FR-002–011/014; AC-002/005; Evidence: H, O, `plan.md`.

Eigenständige Prüfung: Kandidat, neun vollständige Zeilen und Beleggrenzen sind ohne externe Abfrage lesbar. Die Bewertung ist die kleinste nützliche Zwischenlieferung, noch keine Übergabe.
*Independent review finds identity, all nine rows and limits offline. The assessment is the smallest useful increment; handoff remains blocked.*

## US2 / US-002: Nachweislücken zuordnen / Assign evidence gaps (P2)

- [x] T003 [US2] Klassifiziere in `baseline-assessment.md` Sicherheit, Secrets, Plattform, Lernenden-/A11Y- und Dokumentationsanwendbarkeit nach CR-001–005; führe Standards, begründete N/A mit Triggern, offene regulatorische Kontexte und fehlende ABS-DD-Sicherheits-/Architekturbelege samt Pfaden auf. Erhalte ABS-DD Feature 004/Issues als technische Owner, Position 7 als Dokumentprüfung, menschliche Übernahmeverantwortung und Position 8 für eigene Projektprüfungen; unbenannte Personen bleiben Open. / Classify applicability and limits, retain evidence paths and owner responsibilities, and keep missing proof or personal assignments Open. FR-008/014/015; AC-006/007/008; Evidence: `spec.md`, `plan.md`, H, O und `../../docs/security/secure-development/README.md`.

Eigenständige Prüfung: Jede Pflichtlücke benennt Owner, Reviewer oder offene Personenzuordnung, nächste Aktion, Restrisiko und Wiedervorlage vor Übergabe, spätestens 2026-12-31 sowie bei Kandidaten-/Einsatzänderung.
*Every gap identifies ownership, reviewer or missing assignment, action, risk and reassessment before handoff, by the deadline and on scope change.*

## US3 / US-003: Übergabegrenze verstehen / Understand handoff (P3)

- [x] T004 [US3] Schreibe `decision-draft.md` ausdrücklich unsigniert mit Datum, Einsatz, normalisiertem SHA-256 von `baseline-assessment.md`, aktuellem Hold (Übergabe gesperrt), Übernahme Open und Position 8 Blocked; nenne Sperrgründe, Restrisiken, Owner/Reviewer und messbare Bestätigungskriterien: alle anwendbaren Pflichtbelege für denselben Kandidaten/Einsatz plus ausdrückliche menschliche Entscheidung. / Write an unsigned draft reflecting the actual hold and both measurable confirmation conditions; risk acceptance cannot replace proof. FR-012–014; AC-003/004/008; Evidence: `baseline-assessment.md`, H, O, `autonomous-run-gate-requirements.json`.
- [x] T005 [US3] Dokumentiere und prüfe in `baseline-assessment.md` beide Entscheidungszweige anhand bestehender Gates INPUT, SERIES, STATE, EVIDENCE und DOCS; erfasse C-01 (Manifestwert Verified, Quellbindung Open), AC-003/004 sowie Plattform-/Kandidaten-Negativfall AC-006. Bestätigung bleibt hypothetisch; reale Gate-Befehle, Plattform, Umfang und Exitcodes nur aus vorhandener Coordinator-Evidence übernehmen, fehlende Ausführung Open lassen. / Verify documentary hold and hypothetical confirmation using existing evidence only, without new operations or invented gate passes. FR-006/011–015; AC-001–008; Evidence: `baseline-assessment.md`, `decision-draft.md`, O und `autonomous-run-gate-requirements.json`.

Eigenständige Prüfung: Fehlender Pflichtbeleg oder fehlende menschliche Entscheidung ergibt Hold; ausschließlich beide erfüllten Bedingungen erlauben hypothetisch Bestätigung. Das Dokument erteilt keine Freigabe.
*Either missing proof or missing human adoption yields hold; only both complete conditions permit hypothetical confirmation. The document grants no approval.*

## Abschlussprüfung / Final verification

- [x] T006 Prüfe in `baseline-assessment.md` und `decision-draft.md` lokale Dokumentverweise, normalisierte Hashes, DE/EN-Gleichwertigkeit, textliche Nachweisgrenzen und Folge-/Ablösereferenzen; halte H historisch, Position 5 historisch, Position 39 allein beratend, Position 8 Blocked und technische Folgearbeit bei ABS-DD Feature 004/Issues. Erfasse fehlende Referenzen Open; Kandidatenwechsel verlangt Neubewertung, keine Löschung oder Ablösung dieses Kandidaten aus eigener Autorität. / Verify links, hashes, proof boundaries and retirement/follow-up references while preserving owners and ordering. FR-001/002/014/015; AC-001/005–008; Evidence: `plan.md`, H, O, `../../requirements/intakes/series/home-baseline-delivery/manifest.json` und vorhandene DOCS-Gate-Evidence.

## Verbindliches Abnahmeinventar / Stable acceptance inventory

Nur Quelle `https://github.com/hindermath/absdd-image-sandbox`, Commit `69d367bb4499e2e491107815837dd6cbf1421279`, Image-ID `sha256:9faa59f0483ecc7033a3c5d0748b9f6024a171b0222ccff5be2a9f4691fa8944`, Manifest-Digest `sha256:4518fc1dd071c7fbcaada5741ce1118577a8bf958c244ab421ea027e4a0e0200`; ARM64 macOS, Podman-VM, `linux/arm64`, Profil `all`, lokale Oberfläche und begrenzte freigegebene Arbeitsverzeichnisse.
*Only this pinned source/image and local development scope apply. No candidate substitution or platform inference is allowed.*

Offene Pflichtbelege: reproduzierbarer exakter Build mit Basis-Pins; versionierte Compose-Konfiguration samt lokalem Port-Override; genutzte Toolversionen mit Linux/ARM64-Smoke-Nachweis; Manifest–Build–Quellbindung; dauerhafte digestgebundene SBOM und relevante CVE/VEX-Bewertung; praktischer Credential-/Logschutz; freigegebene Mount-Pfade/Rechte samt erlaubten/abgewiesenen Schreibzugriffen; lokale Ports/Egress samt Durchsetzung; Herkunft desselben Images durch CI oder gleichwertige lokale Evidence. Registry-Digest ist nur bei diesem unverteilten Einsatz N/A, Neubewertung bei Verteilung.
*Pending proof covers exact build, local configuration, versioned tool checks, source binding, retained inventory/vulnerability assessment, credential/log protection, mount and network enforcement, and same-image provenance. Registry digest is N/A only while undistributed.*

Jede Zeile enthält Begründung, Datum/Fundstelle, Kandidat/Plattform, Grenze, Owner, Reviewer, Restrisiko, Aktion, Übergabewirkung und Wiedervorlage. `Applicable/N/A/Open`, `Fulfilled/Partly Fulfilled/Not Fulfilled/Not Assessed` und `Verified/Open/N/A` bleiben getrennt; N/A braucht Grund, Trigger und Umsetzung Not Assessed. Ein beobachteter Digest schließt die offene Quellbindung bei `revisionLabel=null` nicht; `healthy`, HTTP 200 und gespeicherte Rechte beweisen keine Durchsetzung.
*Each row retains all metadata and separate applicability, implementation and evidence states. Scoped N/A needs rationale and trigger. Observed identity, health, reachability and settings do not establish provenance or enforcement.*

## Reihenfolge, Prüfgrenzen und Dokumentation / Order, validation limits and documentation

Reihenfolge: T001 → T002 → T003 → T004 → T005 → T006; keine parallelen Agenten oder Aufgaben, da dieselben zwei Dokumente voneinander abhängen. Nach T001–T003 steht die Bewertung; nach T004–T006 ist das dokumentarische Paket prüfbar. Hashes erst nach finalem Bewertungsstand bilden: strikt UTF-8 lesen, ein führendes BOM entfernen, CRLF/CR zu LF normalisieren, SHA-256 berechnen; keine gegenseitige selbstreferenzielle Hashbindung erzeugen.
*Execute sequentially because the same two documents depend on each other. Finalise the assessment before hashing; use strict UTF-8, remove one BOM, normalise newlines, and avoid circular hash references.*

Bestehende Gate-Ausführung und unabhängige Phasenvalidierung bleiben beim Coordinator; vorhandene Evidence darf gelesen werden. Keine Builds, neuen Laufzeit-/Netzwerkprüfungen, Podman-Schreibaktionen, Credential-Lektüre, Dienste, Git-Lieferung, Serien-/Run-State-Änderung oder Baseline-Freigabe. REMOTE, RUNTIME_CHANGE und PROJECT_TESTS bleiben begründet N/A nach Gate-Vertrag. Dokumentprüfung auf macOS belegt keine andere Plattform. Praktische Tastatur-/Screenreader-, Produkt- und Schulungsabnahme bleiben offen.
*The coordinator owns gate execution and independent phase validation. Read existing evidence only; perform no operational changes, delivery or approval. Documentary checks do not transfer across platforms or establish practical accessibility/product acceptance.*

Dokumentationsauswirkung: **UpdateRequired**, featurelokal, `sourceOnly`, DE zuerst/EN danach, ungefähr B2; Schlüsselbegriffe erklären, klare Links und textliche Zustände nach anwendbarer WCAG 2.2 AA. Mermaid entfällt, da Reihenfolge und beide Entscheidungszweige vollständig textlich beschrieben sind. Sechs offene Implementierungsaufgaben; eine abgeschlossene Aufgabenplanungsaufgabe. Optionale Commit-Hooks übersprungen; keine Umsetzung oder Folgephase gestartet.
*Documentation impact: UpdateRequired for feature-local bilingual sourceOnly content, clear terms, links and textual states. Complete textual order and decision rules need no diagram. Six implementation tasks remain pending; one task-planning phase is complete, without implementation or continuation.*
