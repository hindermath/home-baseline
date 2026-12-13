# Constitution Governance v0.1.2: Level-0-Update / Level-0 update

## Umfang / Scope

Das optionale Profil `constitution-fifteen-governance-presets` bindet
`constitution-governance` v0.1.2 mit Prioritaet 5. Die vierzehn anderen
Presets und das globale Standardprofil bleiben unveraendert. Die historischen
Integrationen [v0.1.0](constitution-governance-installation-v010.md) und
[v0.1.1](constitution-governance-installation-v011.md) bleiben dokumentiert;
v0.1.1 erhielt wegen neuer CodeQL-Befunde keinen GitHub-Release.

*The optional fifteen-preset profile binds Constitution Governance v0.1.2 at
priority 5. The other fourteen presets and global default remain unchanged.
The v0.1.1 tag was not released after new CodeQL findings appeared.*

## Quellen und Pruefung / Sources and verification

| Nachweis / Evidence | Ergebnis / Result |
|---|---|
| Produktkorrektur | [PR #8](https://github.com/hindermath/spec-kit-preset-constitution-governance/pull/8), Head `167f201197c197268aef1e0142c44d0146089eb0`, Merge-Commit `d632ae568e538ba6ffe13105892c68c26e7e1164` |
| Produkt-CI | Exakter PR-Head und `main`: macOS, Ubuntu, Windows und CodeQL gruen; 45 Produktregressionen lokal gruen |
| Version | Annotierter Tag `v0.1.2` zeigt unveraenderlich auf `d632ae568e538ba6ffe13105892c68c26e7e1164` |
| Offizielles Tag-ZIP | SHA-256 `d256d6156987054279bd7f2ab688e92225a2fc1b49ae17a3a1e3522ebf34ea8f`; alle 27 Dateien bytegleich zum Tag-Commit |
| Release-Workflow | [Lauf](https://github.com/hindermath/spec-kit-preset-constitution-governance/actions/runs/49102603239): Build- und Publish-Status vor Lieferung erneut pruefen |
| Installation | `--check-only` und `--dry-run` vor dem Schreibvorgang; Spec-Kit-Installation aus dem geprueften Tag-ZIP; danach 15/15 Matrixeintraege exakt |
| Bindungen | `preset-source-lock.json` bindet Tag, Commit und ZIP-Hash; `preset-installed-lock.json` bindet Registry, Manifest und 27 installierte Dateien |

v0.1.2 oeffnet POSIX-Dateipfade komponentenweise ueber Deskriptoren ohne
Symlink-Folge. Ein Regressionstest tauscht den uebergeordneten Pfad genau
vor dem letzten Oeffnen aus und beweist, dass der Zugriff am bereits
gebundenen Verzeichnis bleibt. Windows haelt den geprueften Elternordner
waehrend des Lesens fest. Git-Provenienzaufrufe sind auf feste Unterbefehle,
einen geprueften absoluten Git-Pfad und gebundene Referenzen beschraenkt.

*POSIX reads walk directory descriptors without following links; a regression
swaps an ancestor before the final open and proves the read stays on the
bound directory. Windows pins the checked parent while reading. Git
provenance uses a validated absolute executable, fixed commands and bound
references.*

Die CodeQL-Alerts und Review-Threads aus Level-0-PR #411 werden nur nach
erneuter Pruefung des aktuellen v0.1.2-Heads dispositioniert. Die
Produkt-CI allein beweist nicht den Alert-Status der installierten Kopie.

*The Level-0 CodeQL alerts and review threads receive a disposition only
after a fresh check of the v0.1.2 PR head. Product CI alone does not establish
the installed copy's alert state.*

## Grenzen / Boundaries

Die installierte Preset-Kopie und generierte Constitution-Kommandos sind
`sourceOnly`. Home Sync verteilt nur `homeRuntime`: zentrale Matrix und
gemeinsame Guidance. Feldtests A–D, Level-1/2-Installationen und die serielle
Community-Einreichung sind eigene Entscheidungen. Bestehende Feldtests von
v0.1.0 werden nicht als v0.1.2-Nachweis umgedeutet.

*The installed preset and generated Constitution commands remain source-only.
Home Sync carries the central matrix and shared guidance. Scenario A–D trials,
Level 1/2 installs and community submission have separate authority. Earlier
field tests do not become v0.1.2 evidence.*

## Dokumentationsauswirkung / Documentation impact

`UpdateRequired`: Versionsbindung, Installationsbeleg und gemeinsame Guidance
werden aktualisiert. Die Level-0-Verfassung und die 14er-Standardmatrix
erhalten keine neue fachliche Regel.

*The documentation decision is `UpdateRequired`: update version binding,
installation evidence and shared guidance. The Level-0 constitution and
fourteen-preset default matrix retain their existing policy.*
