<!-- intake-authoring:begin -->
# [Intake Title]

**Status:** [Ready for review or blocked draft]
**Audience:** [Primary audience]
**Assumed prior knowledge:** [Explicit boundary; do not assume Spec Kit experience]
**Profile:** [Resolved project profile]

## Purpose

[Why this work is needed and what outcome it should enable.]

## Current State

[Existing behavior, evidence, constraints, and relevant predecessor state.]

## Target State

[Observable target outcome without inventing missing product decisions.]

## Scope

[Included work and boundaries.]

## Non-Goals

[Explicitly excluded work.]

## Requirements

- **FR-001:** [Atomic and testable requirement.]

## Quality And Governance

[Security, privacy, accessibility, platform, supply-chain, language, and
evidence applicability.]

For learner-facing intakes, state how technical and Spec Kit terms are
explained on first use and how dependencies, status, decisions, and next
actions remain available as ordered text.

## Dependencies And Risks

[Ordering, owners, constraints, stop boundaries, and follow-ups.]

## Expected Artifacts And Evidence

[Deliverables and proof paths.]

## Acceptance Criteria

- **AC-001:** [Measurable acceptance statement.]

## Assumptions And Open Questions

[Documented assumptions and stable open-decision IDs.]

<!-- intake-authoring:prompts -->
## Copy-Ready Spec Kit Prompts

<!-- spec-kit-command-id: speckit.specify -->
### Specify

```text
[Rendered Specify invocation and binding prompt, or BLOCKED - DO NOT RUN]
```

<!-- spec-kit-command-id: speckit.autonomous -->
### Autonomous

```text
[Rendered Autonomous invocation and bounded authority, or BLOCKED - DO NOT RUN]
```

<!-- intake-authoring:end -->

## Prüfbare Abnahmekriterien / Observable acceptance criteria

DE: Beschreibe je Bedienweg die nötige Laufzeit, Eingaben, Grenzen, beobachtbare Ergebnisse, Fehler und Korrekturschritte. Benenne Übergabeprodukte und prüfbare Abnahmekriterien mit Beispielen. Frage Einheiten, Genauigkeit und Rundung nur bei fachlichem Bedarf ab. Kläre fehlende Kriterien vor Freigabe. Die Vorbereitung mehrerer Lastenhefte erlaubt keinen Umsetzungsstart.

EN: For each interface specify runtime, inputs, boundaries, observable outcomes, errors and recovery steps. Name deliverables and testable acceptance criteria with examples. Ask about units, precision and rounding only when relevant. Clarify missing criteria before approval. Preparing multiple intakes does not authorize implementation.

- [ ] DE: Voraussetzung · Aktion · erwartetes Ergebnis · Gegenprobe · Korrektur · Nachweis. Beispiel für einen Import mit Pflichtkennung: Eine leere Kennung ergibt einen Zeilenfehler. Nach Korrektur wird der Datensatz genau einmal übernommen.
- [ ] EN: Precondition · action · expected outcome · negative case · recovery · evidence. For an import requiring an identifier, an empty identifier yields a row error. After correction the record is imported exactly once.

## Nutzungshilfe / Reader help

DE: Einen klar begrenzten Arbeitsauftrag mit Herkunft und Änderungsrechten vorbereiten. Diese Vorlage ist ein auszufüllender Starter, kein bestandener Nachweis. Vorhandene passende Evidence weiterverwenden.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-intake-authoring-governance/blob/main/docs/user-guide.md).

EN: Prepare a bounded work request with provenance and change authority. This template is a starter to complete, not passed evidence. Reuse suitable existing evidence.
Keep technical field names and states unchanged; never alter them just to pass.
See the [English reader path](https://github.com/hindermath/spec-kit-preset-intake-authoring-governance/blob/main/docs/user-guide.EN.md)
for introduction, terms, example, result and troubleshooting.
