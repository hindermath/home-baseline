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
| Release-Workflow | [Lauf](https://github.com/hindermath/spec-kit-preset-constitution-governance/actions/runs/49100467197): Build gruen; Publish wegen neuer CodeQL-Befunde vor Veroeffentlichung abgebrochen |
| Installation | `--check-only` und `--dry-run` vor dem Schreibvorgang; Spec-Kit-Installation aus dem geprueften Tag-ZIP; danach 15/15 Matrixeintraege exakt |
| Bindungen | `preset-source-lock.json` bindet Tag, Commit und ZIP-Hash; `preset-installed-lock.json` bindet Registry, Manifest und 27 installierte Dateien |

Das Update uebernimmt die Sicherheitskorrekturen von v0.1.1 einschliesslich
der in Level-0-PR #411 gemeldeten CodeQL-Stellen. Die Hinweise werden erst nach
erneuter Pruefung des aktuellen PR-Heads als geloest markiert.

*The update carries v0.1.1 security fixes, including the locations reported
on Level-0 PR #411. Review threads are resolved only after checking the new
PR head.*

### Offene CodeQL-Triage auf PR #411 / Open CodeQL triage on PR #411

Diese Zwischenbewertung ist keine Freigabe. Der v0.1.1-Publish-Lauf wurde
vor der Veroeffentlichung gestoppt. [Produkt-PR #8](https://github.com/hindermath/spec-kit-preset-constitution-governance/pull/8)
behebt die bei der Triage erkannte Luecke beim komponentenweisen Pfadzugriff
und haertet Git-Provenienzaufrufe fuer v0.1.2. Die Alerts bleiben offen.

*This interim review is not an approval. The v0.1.1 publish job was stopped
before release. Product PR #8 hardens path access and Git provenance for
v0.1.2. The alerts remain open.*

Der CodeQL-Lauf auf Head `5b22fd1458f630d5d3993b2df4d2d029e8ae0246`
hat die alten Alerts #220, #221, #223 und #224 als `fixed` erkannt.
Alert #222 bleibt an `safe_file` offen. Neu sind #225–#228
(`py/command-line-injection`) und #229–#234 (`py/path-injection`). Diese elf
Meldungen wurden einzeln auf ihre Quelle, den Zielaufruf und die davorliegenden
Kontrollen geprueft:

| Alerts | Datenfluss und Begrenzung / Flow and boundary | Gegenpruefung / Countercheck |
|---|---|---|
| #222, #229, #230 | `safe_file` liest nur den vom lokalen Aufrufer benannten Pfad. Vor dem Lesen werden `..` und Symlink-Komponenten abgewiesen; `lstat`, `O_NOFOLLOW`, `fstat`, Inode-Abgleich und Groessenlimit verhindern einen Wechsel der Enddatei und unbegrenzte Lesevorgaenge. Die Dateibytes erscheinen nicht im Fehlerergebnis. | `test_hash_and_symlink_are_rejected`, `test_candidate_path_with_symlink_ancestor_is_rejected`, `test_read_only_modes_leave_repo_and_index_unchanged` |
| #231, #232 | `safe_directory` liest nur Metadaten der separat vom Operator gewaehlten Roots. Symlinks und unter POSIX fremd beschreibbare Verzeichnisse werden abgewiesen; Windows prueft Owner und DACL. | `test_selected_trust_root_rejects_replaceable_ancestor`, `test_windows_lower_trust_write_acl_blocks_apply` |
| #233, #234 | `_pin_windows_directory` oeffnet das Root mit `OPEN_REPARSE_POINT`, haelt den Handle bis nach der Operation und prueft Reparse-Flag sowie Objektidentitaet. Die markierten `is_dir`/`lstat`-Aufrufe sind Metadatenpruefungen. | `test_windows_validation_holds_repository_against_rename`, `test_windows_approval_binds_repository_object` |
| #225–#228 | Alle `subprocess.run`-Aufrufe uebergeben eine Argumentliste und kein Shell-Kommando. `git_executable` liefert nur einen absoluten, nicht verlinkten, geschuetzten Git-Pfad. `git_value` wird ausschliesslich mit festen Unterbefehlen aufgerufen. `committed_bytes` bekommt fuer Parent-Commits einen 40-stelligen Hex-Hash und fuer die Registry einen festen relativen Pfad; der Parent-Pfad muss vor dem Aufruf zur registrierten Hierarchie passen. | `test_repository_git_executable_is_never_searched`, `test_posix_git_ignores_repository_path_entry`, `test_unregistered_parent_is_rejected_before_file_read`, `test_registered_target_requires_exact_trusted_workspace_path` |

Die Eingaben sind lokale CLI-Datei- und Repository-Auswahlen. Dennoch
verhindert die v0.1.1-Vorpruefung nicht zuverlaessig einen zeitgleichen
Austausch einer uebergeordneten Pfadkomponente. Daher werden die Alerts nicht
pauschal als Fehlalarm geschlossen. Die v0.1.2-Korrektur und der neue
Level-0-CodeQL-Lauf muessen vor der Disposition geprueft werden.

*The inputs are local CLI file and repository selections, but the v0.1.1
precheck does not reliably prevent a concurrent ancestor swap. The alerts
are not broadly dismissed. The v0.1.2 fix and a fresh Level-0 CodeQL run
must be checked before disposition.*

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
