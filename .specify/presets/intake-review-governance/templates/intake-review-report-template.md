# Intake Review Report

## Identity

- Review ID:
- Mode:
- Policy:
- Outcome:
- Reviewed targets and normalized hashes:

## Findings

| ID | Severity | Category | Target | Disposition | Evidence |
|---|---|---|---|---|---|

## Questions And Decisions

| ID | Owner | Decision or answer | Evidence | Date |
|---|---|---|---|---|

## Coverage

Record individual dimensions, series relations, and campaign worker
applicability separately. Repeated worker use of one intake is not a repeated
semantic review.

## Residual Risk

`ReadyWithAcceptedRisks` requires a human owner, rationale, acceptance date,
evidence, and re-evaluation trigger for every Medium or Low risk. Autonomous
agents cannot accept risk.
Accepted results mark closed findings `Resolved` or `Remediated` and residual
findings `AcceptedRisk`; each residual finding has one matching risk entry with
the same ID and severity.

## Konsistenz zwischen Schnittstellen / Consistency across interfaces

DE: Vergleiche pro Anforderung die Voraussetzungen, Grenzwerte, erwarteten Ergebnisse und Korrekturschritte aller betroffenen Schnittstellen. Belege Widersprüche mit beiden Fundstellen. Fehlt ein prüfbares Abnahmekriterium oder ist ein Unterschied ungeklärt, fordere eine fachliche Entscheidung an. Lege keine Regel selbst fest.

EN: Compare prerequisites, boundaries, expected outcomes and recovery steps for each affected interface. Cite both sources of a contradiction. Request a domain decision for an unexplained difference or a missing testable acceptance criterion. Never choose the business rule automatically.

- [ ] DE: Anforderung · Schnittstelle · Eingabe · Soll · Fehler · Wiederholung · Fundstellen · Entscheidung. Schließt ein Weg die Grenze ein und der andere sie aus, ist vor der Freigabe zu klären, ob der Unterschied gewollt ist.
- [ ] EN: Requirement · interface · input · expected result · error · retry · sources · decision. If one path includes the boundary and another excludes it, resolve the difference before approval.

## Nutzungshilfe / Reader help

DE: Einen bestehenden Arbeitsauftrag fachlich prüfen, ohne ihn still zu reparieren. Diese Vorlage ist ein auszufüllender Starter, kein bestandener Nachweis. Vorhandene passende Evidence weiterverwenden.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-intake-review-governance/blob/main/docs/user-guide.md).

EN: Assess an existing work request without silently repairing it. This template is a starter to complete, not passed evidence. Reuse suitable existing evidence.
Keep technical field names and states unchanged; never alter them just to pass.
See the [English reader path](https://github.com/hindermath/spec-kit-preset-intake-review-governance/blob/main/docs/user-guide.EN.md)
for introduction, terms, example, result and troubleshooting.
