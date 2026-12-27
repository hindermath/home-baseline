---
name: speckit-intake-series-next
description: List every currently eligible intake target or exact blockers without
  starting work.
compatibility: Requires spec-kit project structure with .specify/ directory
metadata:
  author: github-spec-kit
  source: preset:intake-sequencing-governance
---

# Speckit Intake Series Next Skill

## User Input

```text
$ARGUMENTS
```

Select candidates only from a valid, current named series.

1. Run the read-only status contract first.
2. A target is eligible only when its lifecycle permits selection and every
   binding predecessor is `Completed`.
3. Require exactly one `Eligible` target when the manifest declares a preferred
   next intake. More than one is invalid. An eligible result is ordering
   evidence only and grants no implementation, push, PR, merge, bypass, or
   provider authority.
4. Report all eligible targets in visible order. If none are eligible, report
   each exact blocker and evidence path. For a valid `Idle` series, report that
   no active intake exists and do not treat this as an error.
5. Distinguish preferred order and shared-writer serialization from binding
   functional dependencies.
6. Revalidate downstream review freshness and user authority only when a later
   command is separately invoked.
7. Never start Intake Review, Specify, Autonomous, or Parallel Autonomous.

Finish with a copy-ready suggested command only; do not execute it.

## Geprüfte Vorgängerergebnisse / Verified predecessor outputs

DE: Prüfe vor jedem Wechsel und nach Unterbrechungen erneut die freigegebene Reihenfolge, verbindliche Vorgänger und Ergebnisse. Für geprüfte Übergaben im Manifest requireHandoffs auf true setzen. Binde je abgeschlossenem Ziel eine eigene Ergebnisdatei mit handoffPath relativ zum Repository und handoffSha256 über die Originalbytes. Bei ISG010 anhalten. Die Anzeige des nächsten Ziels erteilt keine Startfreigabe.

EN: Before every transition and after interruptions revalidate approved order, binding predecessors and outputs. Set requireHandoffs to true in the manifest for verified handoffs. Bind a distinct output per completed target using repository-relative handoffPath and handoffSha256 over raw bytes. Stop on ISG010. Showing the next eligible target never authorizes starting it.

## Nutzungshilfe / Reader help

DE: Abhängigkeiten und Reihenfolge vorhandener Arbeitsaufträge erklären, ohne ihre Arbeit zu starten. Diese Command-Erklärung ändert keine Berechtigungen oder Voraussetzungen.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-intake-sequencing-governance/blob/main/docs/user-guide.md).

EN: Explain dependencies and order of existing work requests without starting their work. This command explanation changes no authority or prerequisites.
Keep technical field names and states unchanged; never alter them just to pass.
See the [English reader path](https://github.com/hindermath/spec-kit-preset-intake-sequencing-governance/blob/main/docs/user-guide.EN.md)
for introduction, terms, example, result and troubleshooting.
