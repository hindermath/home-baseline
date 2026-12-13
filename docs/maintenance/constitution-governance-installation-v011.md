# Constitution Governance v0.1.1: Level-0-Update / Level-0 update

## Umfang / Scope

Das optionale Profil `constitution-fifteen-governance-presets` bindet
`constitution-governance` v0.1.1 mit Prioritaet 5. Die vierzehn anderen Presets
und das globale Standardprofil bleiben unveraendert. Die v0.1.0-Integration
ist unter [v010](constitution-governance-installation-v010.md) historisch
dokumentiert.

*The optional fifteen-preset profile binds Constitution Governance v0.1.1 at
priority 5. The other fourteen presets and the global default profile remain
unchanged. The v0.1.0 integration remains documented separately.*

## Quellen und Pruefung / Sources and verification

| Nachweis / Evidence | Ergebnis / Result |
|---|---|
| Produktkorrekturen | [PR #6](https://github.com/hindermath/spec-kit-preset-constitution-governance/pull/6), Merge-Commit `05f969fbffb338b028412b1dcdeef29636727b2b` |
| Release-Workflow-Korrektur | [PR #7](https://github.com/hindermath/spec-kit-preset-constitution-governance/pull/7), Merge-Commit `26720add884680d41dce831cd299e145cbeaec87` |
| Version | Annotierter Tag `v0.1.1` zeigt unveraenderlich auf `26720add884680d41dce831cd299e145cbeaec87` |
| Offizielles Tag-ZIP | SHA-256 `1076a57a31542f33d325c2fe2a4af7326799393b89c2e36f94f8b13356f813d2`; alle 27 Dateien bytegleich zum Tag-Commit |
| Produkt-CI | `main` auf exakt diesem Commit: macOS, Ubuntu, Windows und CodeQL gruen |
| Release-Workflow | [Lauf](https://github.com/hindermath/spec-kit-preset-constitution-governance/actions/runs/49100467197): Build gruen; Publish-Status vor Lieferung erneut pruefen |
| Installation | `--check-only` und `--dry-run` vor dem Schreibvorgang; Spec-Kit-Installation aus dem geprueften Tag-ZIP; danach 15/15 Matrixeintraege exakt |
| Bindungen | `preset-source-lock.json` bindet Tag, Commit und ZIP-Hash; `preset-installed-lock.json` bindet Registry, Manifest und 27 installierte Dateien |

Das Update uebernimmt die Sicherheitskorrekturen von v0.1.1 einschliesslich
der in Level-0-PR #411 gemeldeten CodeQL-Stellen. Die Hinweise werden erst nach
erneuter Pruefung des aktuellen PR-Heads als geloest markiert.

*The update carries v0.1.1 security fixes, including the locations reported
on Level-0 PR #411. Review threads are resolved only after checking the new
PR head.*

## Grenzen / Boundaries

Die installierte Preset-Kopie und generierte Constitution-Kommandos sind
`sourceOnly`. Home Sync verteilt nur `homeRuntime`: zentrale Matrix und
gemeinsame Guidance. Feldtests A–D, Level-1/2-Installationen und die serielle
Community-Einreichung sind eigene Entscheidungen. Bestehende Feldtests von
v0.1.0 werden nicht als v0.1.1-Nachweis umgedeutet.

*The installed preset and generated Constitution commands remain source-only.
Home Sync carries the central matrix and shared guidance. Scenario A–D trials,
Level 1/2 installs and community submission have separate authority. Earlier
field tests do not become v0.1.1 evidence.*

## Dokumentationsauswirkung / Documentation impact

`UpdateRequired`: Versionsbindung, Installationsbeleg und gemeinsame Guidance
werden aktualisiert. Die Level-0-Verfassung und die 14er-Standardmatrix
erhalten keine neue fachliche Regel.

*The documentation decision is `UpdateRequired`: update version binding,
installation evidence and shared guidance. The Level-0 constitution and
fourteen-preset default matrix retain their existing policy.*
