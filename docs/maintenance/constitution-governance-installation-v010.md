# Constitution Governance v0.1.0: Level-0-Integration / Level-0 integration

## Umfang / Scope

Das [Produktrelease](https://github.com/hindermath/spec-kit-preset-constitution-governance/releases/tag/v0.1.0)
ist die einzige Preset-Quelle. Level 0 installiert es mit Prioritaet 5 im
optionalen Profil `constitution-fifteen-governance-presets`. Die bisherige
14er-Matrix und `defaultProfile` bleiben verfuegbar. Die neue Matrix kopiert
die 14 Eintraege unveraendert und fuegt `constitution-governance` v0.1.0 hinzu.

*The published product release is the sole preset source. Level 0 opts into
the fifteen-preset profile at priority 5. The fourteen-preset matrix and
global default remain available. The new matrix adds only this preset.*

## Pruefung / Verification

| Nachweis / evidence | Ergebnis / result |
|---|---|
| Produkt-PR | [#1](https://github.com/hindermath/spec-kit-preset-constitution-governance/pull/1), Head `9bf45c4fb3327208b9af97c18569c159796e6340`, Merge-Commit `5629b2d6524627ea80bc04fba010ec6eecc917f9` |
| Release | Tag `v0.1.0` zeigt auf den Merge-Commit; GitHub Release und Tag-Regeln sind unveraenderlich |
| Offizielles Tag-ZIP | SHA-256 `a38620826b1e8ac2f039329dfc32059dd994f268068ef4767d7bb25e7c608fa2` |
| Release-ZIP | SHA-256 `0ef0c13d9d02ea55fa6aba345d02f182fb1ff6713de50b2d07b341bf9e9e8957` |
| SPDX-2.3-SBOM | SHA-256 `3936866c1ab77f3d07b98e048582cb83f7b6f5f3ce4bd3f0447a42dc13ef01b8` |
| Bytevergleich | Beide ZIPs und die frische Installation enthalten alle 27 getrackten Dateien bytegleich zu `main` |
| Attestation | `gh attestation verify` fuer das Release-ZIP erfolgreich |
| Produkt-CI | macOS, Ubuntu, Windows und CodeQL gruen auf exakt geprueftem PR-Head; main-CI gruen |
| Codex Security Standard Scan | Exakter PR-Head, keine meldepflichtigen Befunde; lokale Restgrenzen: semantische Regelpruefung und Abbruch-/Konkurrenzfall |
| Installation | `--check-only` meldete vorab nur die fehlende ID; `--dry-run` zeigte den neuen Installationsschritt; nach Installation `--check-only`: 15/15 exakt |
| Source-/Installed-Lock | Tag-Commit, Tag-ZIP-Hash und 27-Dateien-Istbindung in den getrennten Locks ergänzt; bestehende 14 Einträge unverändert |
| Spec Kit | `preset list`, `info`, `resolve` und vier generierte Kommandos fuer die verbundenen Agenten geprueft |

Die installierte Kopie unter `.specify/presets/constitution-governance/` ist
Projektzustand. `sync-home.*` verteilt nur `homeRuntime`; installierte
Preset-Payloads und die optionalen Constitution-Kommandos sind hier
`sourceOnly`. Die zentrale Matrix und die gemeinsame Guidance werden nach
gepruefter Level-0-Lieferung per Home Sync verteilt.

*The installed package remains project state in Level 0. Home Sync distributes
the central matrix and shared guidance; optional Constitution command files
remain source-only.*

## Anwendbarkeit und naechste Erprobung / Applicability and next field tests

Neuerstellung ohne vorhandene Verfassung und ohne Core-Constitution-Aufruf,
Parent-Bindung, Fork-Registrierung, Addenda, Vorschau, Update, Rollback und
read-only-Pruefungen sind durch die Produkt-Regressionstests gedeckt. Der
Validator entscheidet semantische Regelkonflikte nicht selbst; sein Ergebnis
ersetzt keine menschliche Verfassungspruefung.

Die Szenarien A–D werden jeweils **vor Feature 1** mit v0.1.0 erprobt, sobald
die Testprojekte dafuer eigens freigegeben sind. Abgeschlossene historische
Laeufe werden nicht als v0.1.0-Nachweis gewertet. Der reale `cc65`-Fork-Pilot
benoetigt einen gesonderten Auftrag. Weitere Level-1/2-Installationen und die
serielle Community-Einreichung folgen ebenfalls nur nach gesonderter
Freigabe durch Thorsten.

*Scenario A–D trials belong before Feature 1 after their own authorization.
Past runs are not evidence for v0.1.0. The cc65 fork pilot, broader rollout
and serial community submission have separate authority.*

## Dokumentationsauswirkung / Documentation impact

`UpdateRequired`: Der neue optionale Profilname, die Installationsmethode und
der Scope werden in zentraler Matrix, Profil- und Propagationskatalog, README, gemeinsamer
Guidance und dieser Referenz dokumentiert. Die Level-0-Constitution bleibt
fachlich gleich, weil das Preset keine neue globale Pflicht einfuehrt.
Generator-Templates fuer Level 1/2 bleiben deshalb beim bestehenden Default;
der neue Pilot ist nur Level 0 zugeordnet. Re-Evaluation bei neuer
Preset-Version, Profilzuordnung oder Feldtest-Evidence.

*The documentation decision is `UpdateRequired`. Central references record the
optional profile. The Level-0 constitution and Level-1/2 generator defaults
retain their current policy because this installation adds no global rule.*
