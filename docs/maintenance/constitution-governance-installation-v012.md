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
| Release | [v0.1.2](https://github.com/hindermath/spec-kit-preset-constitution-governance/releases/tag/v0.1.2); [Workflow](https://github.com/hindermath/spec-kit-preset-constitution-governance/actions/runs/49102603239) mit gruenem Build und Publish |
| Release-Assets | ZIP SHA-256 `eac4eb1371527032a0e7026fb4e67cdcfa9bc9436f9953ec1d58a7f291f417cd`; SPDX-2.3-SBOM `cc7803cdce106997ca192e3977e26d54348c3d63f817a4eb272737cf0f5dfc55`; `SHA256SUMS` `32cecf092f3be22ee179d32298963a20e5da369acdf13c94ebfe97ea4a052abc`; Checksummen und Provenance-Verifikation erfolgreich |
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

Die CodeQL-Alerts und Review-Threads aus Level-0-PR #411 wurden auf dem
installierten v0.1.2-Head erneut geprueft. Die Produkt-CI allein diente
nicht als Nachweis fuer den Alert-Status der installierten Kopie.

*The Level-0 CodeQL alerts and review threads were rechecked on the installed
v0.1.2 PR head. Product CI alone was not used as proof of the installed
copy's alert state.*

### CodeQL-Einzeldispositionen / Individual CodeQL dispositions

Der Level-0-Scan auf der installierten v0.1.2-Kopie meldete elf
High-Taint-Datenfluesse: #222, #225, #226 und #228–#235. Jeder wurde auf
dem exakten PR-Head einzeln mit Quellstelle, Datenfluss, Schutzmassnahme und
Negativtest geprueft und mit eigener Begruendung als Fehlalarm dispositioniert.
Die zuvor erkannte echte Luecke beim POSIX-Vorfahrenwechsel wurde bereits im
Produkt-PR #8 durch komponentenweise deskriptorrelative Zugriffe korrigiert.

| Alerts | Senke und Korrektur / Sink and correction | Gepruefte Negativfaelle / Checked negatives |
|---|---|---|
| #222, #229, #230 | Windows-Dateilesen: Der Elternordner ist vor `lstat` und `os.open` durch einen No-Delete-Handle fixiert und wird auf Symlink und fremde Schreibrechte geprueft. Dateityp, Inode und Groesse werden vor dem Lesen kontrolliert. | Symlink-Vorfahre wird blockiert; Windows-ACL- und Root-Handle-Fixtures auf nativer Windows-CI gruen. |
| #231, #232 | `safe_directory` prueft Metadaten des explizit gewaehlten lokalen Roots; POSIX oeffnet jede Komponente mit `O_NOFOLLOW`, Windows kontrolliert Owner und DACL. Die in #232 markierte `path.stat`-Verzweigung ist nach dem frueheren POSIX-Return und dem Windows-Zweig unerreichbar. | Austauschbarer POSIX-Root und fremd beschreibbarer Windows-Ordner werden abgewiesen. |
| #233, #234 | `_pin_windows_directory` prueft das Reparse-Flag eines bereits geoeffneten Verzeichnis-Handles. Dieser Handle verhindert Umbenennung waehrend der Operation. | Nativer Windows-Test versucht die Umbenennung bei gehaltenem Handle und scheitert. |
| #225, #226, #228, #235 | Git-Provenienz: feste Unterbefehle und Quellpfade, Parent-Commit als 40-stelliger Hexwert, gepruefte absolute Git-Binaerdatei, `subprocess.run` mit Argumentliste ohne Shell; `show` ohne Textkonverter oder externen Diff. | Repository-eigene `git`/`git.exe` auf `PATH`, fremder Parent und nicht registrierter Root werden abgewiesen; macOS-, Ubuntu- und Windows-CI gruen. |

Zusaetzlich beweist `test_file_read_stays_on_opened_directory_during_ancestor_swap`,
dass ein POSIX-Lesezugriff nach Austausch eines Vorfahren beim urspruenglich
gebundenen Verzeichnis bleibt. Die alten Alerts #220, #221, #223 und #224
sind durch CodeQL als `fixed` bestaetigt; #227 ist ebenfalls `fixed`.
Die elf oben genannten Alerts sind einzeln dispositioniert. Die automatische
Freigabepruefung hatte ein pauschales Schliessen abgelehnt; nach der
Produktkorrektur und den Einzelpruefungen wurde keine Sammeldisposition
vorgenommen. GitHub meldet fuer PR #411 einen gruenen CodeQL-Check und null
offene Review-Threads.

*The eleven remaining High taint flows were individually reviewed and
dispositioned after v0.1.2 bound POSIX reads to directory descriptors, pinned
the checked Windows parent, and restricted Git commands and references.
Native tests cover malicious path and executable selection. GitHub now reports
a green CodeQL check and no open review threads on PR #411.*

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
