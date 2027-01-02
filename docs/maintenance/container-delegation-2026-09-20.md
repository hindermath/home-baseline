# Container-Delegation: Lieferung und Aktivierung / Container delegation: delivery and activation

## Stand und Grenze / Status and boundary

Die [Freigabe vom 01.01.2027](secure-trader-owner-approval-2027-01-01.md)
umfasst den gesicherten Wechsel, Prüfung und Vorschau für 21 Ziele.
Eine Reparatur in echten Projekten benötigt einen eigenen Auftrag.
Die folgenden Angaben vom September sind historisch.

The [January 1, 2027 approval](secure-trader-owner-approval-2027-01-01.md)
covers the controlled switch, checks and preview for 21 targets.
Repair in live projects requires a separate request.
The September entries below are historical.

Der Owner hat Container-Delegation und den vollständigen Wartungslauf
beauftragt. Die Umsetzung wird über
`codex/container-maintenance-delegation` geliefert. Code-Lieferung und
erfolgreiche Betriebsabnahme sind getrennte Nachweise.
Am 20.09.2026 hat der Owner ausdrücklich auch die Veröffentlichung des neuen
Level-0-Pakets und den anschließenden Sandbox-Image-Pin mit
`MergeAndSync` einschließlich begrenztem Admin-Bypass genehmigt.
Technische Prüfungen bleiben verbindlich.

Die echte Vorprüfung am 20.09.2026 wurde vor Fetches und Änderungen durch die
Quellbindung blockiert. Run-ID: `6522ecc2-8930-418a-a325-6c3766d3485a`,
Exitcode `2`, finalisierter Status `FAILED`. Das laufende Image enthält
Level-0-Commit `5b3096c244a6b08266916d2cb4ba5981ebafbd67`, aber weder
`maintenance_execution_context.py` noch `maintenance_container_worker.py`.
Ein vollständiger Wartungserfolg wird nicht behauptet.

*The Owner requested container delegation and a full maintenance run.
Implementation is delivered through `codex/container-maintenance-delegation`.
Code delivery and successful operational acceptance are separate evidence.
The real preflight on 20 September 2026 stopped
before fetches or mutations because the embedded source did not match.
Run ID: `6522ecc2-8930-418a-a325-6c3766d3485a`, exit code `2`, finalized
status `FAILED`. The image embeds commit
`5b3096c244a6b08266916d2cb4ba5981ebafbd67` but lacks both delegation modules.
No successful full maintenance run is claimed.*

*On 20 September 2026, the Owner also explicitly approved publishing the new
Level 0 package and updating the sandbox image pin using MergeAndSync with
bounded admin bypass. Technical gates remain mandatory.*

## Vertrag / Contract

### Schema 3: dokumentierte Owner-Entscheidung / Documented owner decision

Stand 08.11.2026: Die ausdrueckliche Owner-Entscheidung und der nachvollziehbare
Repository-Review ersetzen die zusaetzliche kryptografische Owner-Signatur.
Es werden weder Schluessel noch Signaturdateien benoetigt. SHA-256 erkennt
Abweichungen; es beweist nicht die Identitaet oder Zustimmung des Owners.
Agenten duerfen keine Freigabe selbst erteilen oder erweitern. Die erste
Schema-3-Lieferung blieb `PendingOwnerApproval`; erfolgreiche Tests und
Migration aktivieren keine Freigabe. Die danach ausdruecklich erteilte
[Owner-Entscheidung vom 08.11.2026](secure-trader-owner-approval-2026-11-08.md)
erlaubt `OwnerApproved` ausschliesslich fuer das dort benannte Image/Paket.
Das ist keine behauptete Containeraktivierung oder organisatorische Rollenabnahme.

`approvedSourceSha256` bindet die sortierte Pfad-/Hash-Abbildung des vorhandenen
Paketmanifests einschliesslich Manifest, Validator, Worker und Hilfsskripten.
Textdateien verwenden wie bisher LF-normalisierte Bytes. Der Gesamthash
verwendet UTF-8-JSON mit sortierten Schluesseln und kompakten Trennzeichen.
Nur `scripts/config/maintenance-execution-contexts.json` wird ausgeschlossen,
um eine Hash-Selbstreferenz zu vermeiden. Dessen Inhalt wird separat durch
strikte Feldvalidierung und `approvalBindingSha256` geprueft. Die Git-Revision
wird als `sourceRevision` protokolliert, nicht als Freigabebedingung verwendet.
Reine Dokumentations-Commits ausserhalb des Pakets erfordern damit keine neue
Paketfreigabe; jede Aenderung eines gebundenen Paketmitglieds dagegen schon.

Migration: Schema 2 wird mit einer Migrationsmeldung abgewiesen. Nach
technischer Pruefung werden Dokumenthash, tatsaechliche Image-ID,
Paketfingerabdruck, Mounts und Ablaufdatum zusammengestellt; erst die konkrete
Owner-Entscheidung erlaubt `OwnerApproved`. Anschliessend wird der kanonische
Vertrags-Binding-Hash berechnet. Kein automatisches Uebernehmen eines neueren
Images und kein pauschales Deaktivieren von Gates. Maßgeblich ist
`expiresOn` im [Vertrag](../../scripts/config/maintenance-execution-contexts.json)
einschließlich dieses UTC-Tages. Prüfe den dort unter `approvalPath` genannten
Nachweis. Ab dem Folgetag bleibt die Delegation gesperrt.

Vor `preset-profiles` vergleicht der Host den Profilkatalog und die
Preset-Matrizen sowie die Quellenliste mit dem freigegebenen Paket. Bei `PresetMatrixDrift` startet
der Worker für diese Phase weder Prüfung noch Vorschau oder Reparatur.
Eine verlinkte neuere Matrix aktualisiert das eingebaute Paket nicht.

Die Sandbox muss non-root, ohne zusaetzliche Capabilities, mit vollstaendigem
Drop der Podman-Default-Capabilities (oder `ALL`) und `no-new-privileges`
laufen. Die Referenzquelle muss eingebaut oder read-only eingebunden und fuer
den Sandbox-Benutzer unveraenderlich sein. Fehlende Referenz, Paketdrift und
fehlende Owner-Freigabe werden getrennt gemeldet. Diese Aenderung stellt keine
Betriebsaktivierung dar: Image, Container, Volumes und die noch offenen
organisatorischen Rollenfreigaben bleiben unveraendert.

*As of 8 November 2026, an explicit owner decision and traceable repository
review replace the additional cryptographic owner signature. No key or
signature files are needed. SHA-256 detects drift, not owner identity or
consent. Agents must never grant or expand approval themselves. The first
schema-3 delivery remained `PendingOwnerApproval`; migration and tests never
activate it. The subsequently explicit owner decision linked above permits
`OwnerApproved` only for its exact image/package. It does not itself prove
container activation or organizational role approval.
`approvedSourceSha256` hashes the sorted path/hash map of the declared package,
including its manifest, validator, worker and helpers. Text uses LF-normalized
bytes; the aggregate uses sorted, compact UTF-8 JSON. Only the execution
contract is excluded to avoid self-reference; strict field validation and its
separate binding hash protect it against drift. Git `sourceRevision` is
provenance only. Documentation outside the package does not change approval;
bound package changes do. Schema 2 requires explicit migration. Review the
document hash, actual image, package fingerprint, mounts and expiry before an
explicit owner decision permits `OwnerApproved`; then compute the contract
binding hash. No automatic image approval or gate bypass is allowed. Check
`expiresOn` in the [contract](../../scripts/config/maintenance-execution-contexts.json)
and the record at `approvalPath`. Approval includes that UTC day and expires
the next day. Before `preset-profiles`, the host compares the profile catalog
and preset matrices plus the source lock with the approved package. On `PresetMatrixDrift`, the
worker cannot start this phase for checks, previews or repairs. Linking to a
newer matrix does not update the embedded package.
Non-root execution, no added capabilities, the complete Podman default
capability drop set or ALL, no-new-privileges and an immutable embedded or
read-only mounted reference remain required. Missing reference, package drift
and missing owner approval have separate errors. This change does not activate
operations or change images, containers, volumes or pending role approvals.*

### Konkrete Aktivierungsbindung / Concrete activation binding

Die kanonische Schema-3-Konfiguration bindet den neuen Entscheidungsnachweis
direkt im Level-0-Quellklon, relativ zum Home-Verzeichnis. Der bestehende
`approvalPath`-Vertrag wird verwendet; kein Maschinen-Override und keine neue
Pfadauflogik. Andere Checkout-Layouts erfuellen diese konkrete Bindung nicht
stillschweigend. Dokument-, Vertrags- und Paket-Hash werden getrennt geprueft.
Die im Image eingebettete Git-Revision bleibt Herkunftsnachweis, nicht Ersatz
fuer tatsaechliche Paketbytes. Audit-/Sicherungsgates vor dem Containerwechsel
und ausschliesslich lokale Sandbox-Git-Operationen bleiben verbindlich.

The canonical schema-3 contract binds the dated owner evidence directly in the
Level-0 clone through the existing home-relative approvalPath field. There is
no machine override or new path resolver. A different checkout layout does not
silently satisfy this exact binding. Document, contract and package hashes are
checked separately. Embedded Git revision is provenance, not a replacement
for package bytes. Audit/backup gates and sandbox-only local Git still apply.

Documentation Impact: `UpdateRequired`. Zielgruppen / audiences: Maintainer,
Betrieb und Security-Reviewer / operators and security reviewers. Leserpfad /
reader path: dieser Vertrag zur datierten Owner-Entscheidung und danach zum
sicheren Preflight / this contract to dated owner evidence and safe preflight.
Kanonische Quelle / canonical source: Owner-Nachricht und verlinkter Review,
gebunden durch `scripts/config/maintenance-execution-contexts.json`. Owner:
Repository Maintainer. Dokumentklasse / class: ActiveSemantic, Deutsch zuerst /
German first, English second. Navigation: vorhandener Vertragsleserpfad /
existing contract reader path. Distribution: sourceOnly, kein Home-Sync / none.
Nachweis / evidence: exakte Image-/Paketpruefung und Review-Link im datierten
Dokument; keine neue native Plattform- oder A11Y-Abnahme / exact image/package
proof and linked review, no new platform or accessibility acceptance.
Neu bewerten / reevaluate: Image, Paket, Dokument, Mounts, Benutzer oder Frist.

- Der Host besitzt Netzwerk-Git und die zentrale Registry. Fuer beschreibbar
  eingebundene Secure-Trader-Ziele ist Host-Git-Netzwerkzugriff jedoch
  gesperrt, bis ein isolierter, repository-unabhaengiger Transport geprueft
  ist; keine Übertragung von Provider-Zugangsdaten.
- 21 Secure-Trader-Repositories werden ausschließlich in den drei vorhandenen
  Workspace-Mounts bearbeitet. Der Vertrag muss jede aktive Secure-Trader-
  Wurzel vollständig abdecken; eine Teilmenge blockiert den Lauf vor Git.
  Keine neuen Mounts oder stillen Host-Fallbacks.
- Vorabprüfung bindet Container-ID, Image, Freigabedokument und Paket-Hashes.
  Die Hashbindung umfasst auch alle vom Leaf-Worker ausgeführten und direkt
  eingebundenen Hilfsskripte. Das Quellpaket muss für den Containerbenutzer
  schreibgeschützt sein.
- Secure-Trader-Fast-forwards bleiben bis zum geprueften isolierten Transport
  mit `HostGitTransportBlocked` gesperrt.
- Leaf-Worker führen einzelne Phasen aus, niemals rekursive Vollwartung.
- Container-Storage beschränkt sich auf Projektartefakte; keine globalen
  Caches, Images oder Agentenvolumes. Vor Änderungen erfolgt eine Vorschau.
- Die Owner-Freigabe gilt bis einschließlich `expiresOn` (UTC). Sie ersetzt keine ausstehende
  CISO-/ISB-/KIB-Freigabe.

*The host owns network Git and the central registry; credentials are not
transferred. The 21 Secure Trader repositories use only the three existing
workspace mounts; every active Secure Trader root must be covered, and a
partial contract blocks before Git. There are no new mounts or host fallbacks.
Host network Git remains available for non-mapped repositories. It is blocked
for writable mounted Secure Trader targets until an isolated,
repository-independent transport has been reviewed. Preflight binds the
container ID, image, approval document and the complete
executed helper closure. The source package must be read-only to the container
user. Secure Trader fast-forwards report `HostGitTransportBlocked` until that
transport exists. Leaf workers execute individual phases, never
recursive full maintenance. Container storage covers only project artifacts,
not global caches, images or agent volumes; changes require a preview. Owner
approval includes the UTC day in `expiresOn` and does not replace pending approval
by the designated security or AI governance roles.*

## Noch ausstehend / Still pending

### Begrenzter Bundle-Transport / Bounded bundle transport

Der Transport ist in der gemeinsamen Python-Engine implementiert; Bash und
PowerShell verwenden denselben Pfad. Direkte Netzwerk-Git-Aufrufe gegen
Secure-Trader-Checkouts bleiben verboten. Erst ein erfolgreicher Schema-3-
Preflight erlaubt den neuen Transport fuer genau die 21 kanonischen Ziele.
Ein abweichendes Manifest, eine Teilmenge oder eine andere Remote-Adresse
wird abgewiesen. Der kanonische Fleet-Katalog gehoert zur Paketbindung.

Auf dem Host entstehen ausschliesslich frische temporaere Bare-Repositories,
ohne Checkout. System-/Benutzer-Git-Konfiguration und geerbte Git-Variablen
sind abgeschaltet; HTTPS ist das einzige Netzwerkprotokoll. Der ausdrueckliche
Host-`gh`-Credential-Helper liest den vorhandenen Host-Credential-Store.
Hooks, Templates, Submodule und automatische Wartung werden nicht ausgefuehrt.
Remote-Adressen kommen nie aus den eingebundenen Zielrepositories.

Alle Branch-Heads einschliesslich Release-Branches werden geladen; Tags und
Remote-Zustand bleiben unveraendert. Eine gemeinsame Remote-Abfrage gleicht
die Branch-Heads mit dem Fetch ab und prueft zugleich den symbolischen
Default-HEAD. Voruebergehende Netzwerkfehler beim Host-Fetch oder bei dieser
Abfrage erlauben maximal drei Versuche. Authentifizierungsfehler, abweichende
Refs und Sandbox-Importfehler werden nicht wiederholt. Jedes
vollstaendige Bundle bindet Run-ID, Ziel, kanonische URL, Defaultbranch,
Ref-/Commit-Menge, UTC-Zeit und SHA-256. Der Nachweis im Wartungsbericht
enthaelt nur Metadaten, keine Zugangsdaten oder Quelltexte.

Erst nach allen 21 Downloads werden Bundles ueber Standard-Input an den
unveraenderlichen Sandbox-Worker uebergeben, ohne neue Mounts oder Credentials.
Dieser prueft Pfade, Dateityp, Alter (maximal eine Stunde), Hash und Ref-Menge
sowie `git bundle verify`. Bundles mit Voraussetzungen oder unbekannten Refs
sind unzulaessig. Import per lokalem `unbundle` benoetigt weder Remote-URL
noch Netzwerk. Atomare Ref-Transaktionen aktualisieren nur direkte origin-
Tracking-Refs; lokale Branches und Tags bleiben erhalten. Ausser origin/HEAD
sind symbolische Tracking-Refs verboten. Hooks und Credential-Helper bleiben
auch beim Import deaktiviert.

Dry-run und Check-only prüfen das Bundle ohne Import. Fehlt der geprüfte
Remote-Commit lokal, bleibt der Vergleich offen (`RemoteSnapshotPending`).
Nur ein gesondert zugelassenes Update importiert die Tracking-Refs und erlaubt
nur saubere kanonische Branches mit passendem Upstream und ausschliesslich
Fast-forward gegen die gepruefte Commit-ID. Dirty-Resume-Ausnahmen gelten
nicht fuer Secure Trader. Die gemeinsame Mutationsbarriere bleibt erhalten:
ein nicht bereites Flottenziel kann Fast-forwards insgesamt sperren.
Es erfolgt kein Reset, Stash, Branchwechsel, Commit oder Push.

Limits: ein Bundle maximal 1 GiB, alle Bundles eines Laufs zusammen maximal
2 GiB. Erfolgreiche temporaere Host- und Container-Artefakte werden entfernt;
bei Fehlern bleibt der private Host-Laufordner als geschuetzte Diagnose
erhalten. Die Meldung nennt beim Download das Ziel und den fehlgeschlagenen
Schritt, aber keine rohe Provider-Ausgabe. Neue Wartungslaeufe bekommen neue Run-IDs;
alte Artefakte werden nicht automatisch wiederverwendet. Diagnoseordner vor
spaeterer gezielter Bereinigung pruefen; kein globales Temp- oder Podman-Prune.

Vor Betriebsabnahme muessen der neue Quellstand geliefert, die Sandbox-Lock-
Datei gepinnt, das Image gebaut und getestet sowie die konkrete Owner-
Freigabe erneuert werden. Auditexport, Sicherungspruefung und Erhalt aller
Volumes gehen dem Containerwechsel voraus. Der alte Container bleibt
zunaechst gestoppt als Rueckfallmoeglichkeit. Danach Vorschau, gezielter Lauf,
frischer Host-`gh`-Abgleich aller 21 Default-Heads und erneuter Check.
Bei Remote-Bewegung wird einmal erneut synchronisiert; weitere Bewegung
wird offen berichtet. Ein erfolgreicher Quelltest ist keine Betriebsabnahme.

*The shared Python engine implements bounded bundle transport for both shell
entry points. Direct host network Git against Secure Trader checkouts remains
forbidden. Schema 3 preflight and the exact canonical 21-target catalog are
required; the catalog is package-bound. Host downloads use fresh temporary
bare repositories without checkout, with system/user Git configuration and
inherited Git variables disabled. Only HTTPS and the explicit host gh helper
are used. Hooks, templates, submodules and automatic maintenance are disabled.
No URL comes from target configuration. All branch heads, including release
branches, are downloaded; tags and remote repositories are untouched. One
post-fetch query compares branch heads and checks the symbolic default HEAD.
Transient network errors during the host fetch or query allow up to three
attempts. Authentication errors, inconsistent refs and sandbox-import failures
are not retried. Download errors identify the target and failed step without
raw provider output.
Complete bundles bind run, target, URL, default branch, refs, UTC time and
SHA-256. Reports contain metadata, not credentials or source text.*

*All 21 downloads finish before stdin transfer to the immutable sandbox worker.
No mounts or credentials are added. The worker checks paths, type, age (one
hour maximum), digest, exact refs and bundle verification. Prerequisite bundles
and unexpected refs are rejected. Local unbundle needs no network or remote
URL. Atomic no-dereference transactions update only origin tracking refs;
local branches and tags are preserved. Only origin/HEAD may be symbolic.
Import hooks and credential helpers are disabled. Dry-run and check-only verify bundles
without importing objects or refs. If the verified remote commit is missing
locally, comparison remains open (`RemoteSnapshotPending`). Only a separately
authorized update imports tracking refs and permits clean canonical branches with correct upstream and an
exact-OID fast-forward. Dirty resume exceptions do not apply. The shared
fleet barrier can block all fast-forwards if a target is not ready. No reset,
stash, branch switch, commit or push is performed. Limits are 1 GiB per bundle
and 2 GiB per run. Successful temporary artifacts are removed; failed private
host directories are retained for scoped diagnostic review, never reused
automatically. No global temp or Podman pruning is allowed.*

*Operational acceptance requires published source, an updated sandbox source
pin, a tested image and renewed explicit approval for that image/package.
Audit export, verified backup and volume retention precede container replacement;
keep the old container stopped as a fallback. Then preview, update, compare all
21 default heads using fresh host gh metadata and check again. Retry remote
movement once; report further movement as unresolved. Source tests do not
constitute live operational acceptance.*

Die fruehere Fast-forward-Evidence ist durch die neue Host-Transportbarriere
ersetzt. Gezielte Delegationstests pruefen jetzt, dass `fetch`, `ls-remote` und
`pull` fuer gemappte Ziele keinen Host-Prozess starten. Die erste
Gesamtregression bestand mit 287 Tests, darunter 12 ausdrücklich übersprungene
Tests. Native Plattformnachweise werden am veröffentlichten Commit geprüft.
Vor produktiver Aktivierung folgen Veröffentlichung des geprüften Quellpakets,
explizit gepinntes Image-Update unter Erhalt der Volumes, erneute Vorschau,
Vollwartung und abschließender Check-only-Lauf. Neue technische Fehler werden
nicht durch den zuvor genehmigten Admin-Bypass übergangen.

Container-Reparaturen bleiben ausdrücklich zustimmungspflichtig. Dirty-Ziele
und alte Container-Resume-Evidence benötigen separaten Review; sie werden
weder überschrieben noch auf dem Host wiederaufgenommen.

*The earlier fast-forward evidence is superseded by the host transport
barrier. Focused delegation tests now verify that `fetch`, `ls-remote`, and
`pull` start no host process for mapped targets. The first full
regression passed with 287 tests, including 12 explicit skips. Native platform
evidence is checked against the published commit. Before production
activation, publish the reviewed package, update the explicitly
pinned image while preserving volumes, repeat the preview, run full
maintenance and finish with check-only. Previously authorized admin bypass
does not waive new technical failures.*

*Container repairs still require explicit authority. Dirty targets and older
container resume evidence require separate review; neither is overwritten or
resumed on the host.*

## Dokumentationsauswirkung / Documentation impact

Lokaler Nachweis fuer Schema 3 (08.11.2026): 38 Delegationstests (davon ein
nativer Windows-Test auf macOS uebersprungen), 34 Wartungs- und 25
Vertragsregressionen erfolgreich; Bash-/PowerShell-Syntax, Secret-Scan und
Diff-Pruefung erfolgreich. Keine native Windows-Abnahme und kein echter
Secure-Trader-Lauf. Der Statistik-Check meldet Drift; der Renderer verweigert
Schreiben im schmutzigen Arbeitsbaum. Der generierte Block bleibt bis zum
autorisierten Inhaltscommit und getrennten Renderer-Nachlauf unveraendert.

*Local schema 3 proof (8 November 2026): 38 delegation tests (one native
Windows case skipped on macOS), 34 maintenance and 25 contract regressions
completed successfully; Bash/PowerShell syntax, secret scan and diff checks
passed. No native Windows acceptance or live Secure Trader run is claimed.
Statistics verification reports drift; the renderer refuses a dirty worktree.
The generated block remains unchanged pending an authorized content commit
and a separate rendering follow-up.*

`UpdateRequired`. Owner: Workspace-Maintainer. Zielgruppen: Maintainer und
Wartungsoperatoren. Kanonische Quellen: Ausführungsvertrag, beide
Einstiegsskripte und Leaf-Worker unter `scripts/`. Leserpfad: Manpage
`docs/man/maintain-agentic-workspace.1.md` → diese Arbeitsevidence.
Dokumentklasse: Betriebsevidence; Sprache: Deutsch zuerst, Englisch danach.
Diese Datei ist source-only. Runtime- und Paketdistribution sind erforderlich,
aber bis zum Abschluss der Prüfungen und Quellbindung nicht ausgeführt.
Re-Evaluation: vor Veröffentlichung und bei Image-, Mount- oder
Freigabeänderung. Plattformnachweis bisher: macOS; keine Windows-Abnahme.

*Decision: `UpdateRequired`. Owner: workspace maintainer. Readers: maintainers
and maintenance operators. Canonical sources: execution contract, both entry
scripts and leaf workers under `scripts/`. Reader path: maintenance manpage to
this evidence. Document class: operational evidence; German first, English
second. This file is source-only. Runtime/package distribution is required
but has not been performed pending verification and source binding. Reevaluate
before publication and whenever image, mounts or approval change. Platform
evidence currently covers macOS, not Windows acceptance.*

## Offline-Reparatur / Offline repair

Das Image benötigt 15 geprüfte ZIPs unter `/opt/home-baseline-presets`.
Der Worker prüft im freigegebenen Container den Git-Stand, bei Reparatur
zusätzlich die Sauberkeit des Arbeitsbaums. Ohne Netz prüft er Quelle,
Tag, Commit, SHA-256 und Manifest vor der Installation. Nur im Update mit
`--repair-drift` darf er eine Abweichung nach Vorschau lokal beheben.
Die [Installationsanleitung](../man/install-spec-kit-governance-presets.1.md)
beschreibt die Optionen. Die schreibfreie Vorschau zeigt `repairPreview` im Phasenbericht.
Vor dem Schreiben sperrt der Worker den Git-Index und prüft Branch sowie Commit
erneut. Bei regulären Fehlern versucht er die Rücknahme. Bei Abbruch zuerst
prüfen, ob ein Prozess die Sperre noch hält. Sicherungen liegen unter
`old/`, neue Kandidaten unter `new/`. Bei Unterbrechung oder konkurrierenden Änderungen die Sicherung und
`changes.json` unter `.specify/.preset-repair` mit Git und dem Arbeitsbaum
vergleichen. Fremde Änderungen erhalten und vor erneutem Start den Zustand
klären. Keine automatische Löschung einer verbliebenen Sicherung.
Die Freigabe des bisherigen Images gilt nur für das dort gebundene Paket.

The image needs 15 verified ZIPs in `/opt/home-baseline-presets`.
The worker checks the Git revision in the approved container and requires
a clean tree for repair. Before installing offline it verifies source, tag,
commit, SHA-256 and manifest. Only update with `--repair-drift` can repair
drift locally after preview. See the [installer guide](../man/install-spec-kit-governance-presets.1.md).
Read-only preview exposes `repairPreview` in the phase report.
Before publication the worker locks the Git index and checks the branch and
commit again. On ordinary failure it attempts rollback. After interruption
first check whether a process still holds the lock. Backups are under
`old/`, candidates under `new/`. After interruption or concurrent edits,
compare the backup and `changes.json` in `.specify/.preset-repair` with Git and
the working tree. Preserve concurrent edits and reconcile before retrying.
Never automatically delete a retained backup. Existing image approval covers
only the bound package.

### Agenten und Ausführungsrechte / Agents and executable modes

Für die delegierte Vorschau und Reparatur nutzt der Worker ausschließlich den
separaten Generator unter `/opt/home-baseline-cli/bin/specify`. Er entspricht
der [CI-Version](../../.github/workflows/assurance-preset.yml) von Spec Kit
0.12.11. Der Worker prüft, dass der Generator ausführbar ist. Weder die
Datei noch ihre übergeordneten Ordner dürfen für ihn beschreibbar oder
symbolische Links sein. Der interaktive Befehl bleibt getrennt. Auch ein gültiges Manifest
kann verlorene Agentenbefehle oder Ausführungsrechte verdecken. Der Kandidat
muss die bisherigen Befehls- und Skill-Zuordnungen und unter POSIX die
Ausführungsbits aus den geprüften Archiven erhalten. Änderungen daran
erfordern eine Prüfung. Den datierten Owner-Nachweis immer über
`approvalPath` im Vertrag ermitteln und mit seiner Prüfsumme abgleichen.

The worker uses a separate generator at `/opt/home-baseline-cli/bin/specify`
for delegated preview and repair. It matches the [CI pin](../../.github/workflows/assurance-preset.yml)
for Spec Kit 0.12.11. The worker requires an executable generator and rejects
writable files, writable parent directories or symbolic links along this path.
The interactive CLI remains separate. A valid manifest can
hide lost commands or executable permissions. The candidate must preserve
existing command and skill registrations and, on POSIX, the verified archives'
execute bits. Changes require review. Resolve the dated owner record using
the contract's `approvalPath` and check its digest.

### Gerät und Leseumfang / Device and read-only scope

`PresetPreviewOnly` bindet die delegierten Prüfungen und die Vorschau der
Presets an den freigegebenen Mac. Die Bindung umfasst den Wert
`deviceBinding` und das Feld `operationScope` im Vertrag. Der Host berechnet
den Wert aus der lokalen Plattform-ID und 32 zufälligen Bytes in
`~/.home-baseline/evidence/maintenance-device.key` mit HMAC-SHA-256.
Nur der Besitzer darf die Datei lesen. Keine Links, keine Veröffentlichung
des Schlüssels oder der Plattform-ID. Das erkennt einen Gerätewechsel und
ersetzt keine Anmeldung. Bei Verlust, Wechsel oder fehlendem Umfang anhalten
und eine neue Entscheidung einholen. Die bisherige Freigabe ohne diese
Felder reicht für geschützte Projekte nicht mehr.

Mit dieser Freigabe sind nur die Preset-Prüfung, ihre Vorschau und die
zugehörigen Leseprüfungen möglich. Der allgemeine Wartungslauf mit weiteren
Phasen kann deshalb anhalten. Updates, Reparatur und Fast-forward bleiben
gesperrt. Der Host kann für eine Git-Prüfung temporäre Kopien laden.
Die Sandbox prüft diese ohne Import in die Zielprojekte.

`PresetPreviewOnly` binds delegated preset checks and preview to the approved
Mac. Both `deviceBinding` and `operationScope` belong to the contract.
The host computes HMAC-SHA-256 from the platform ID and a private 32-byte
random key in `~/.home-baseline/evidence/maintenance-device.key`. Limit access
to its owner. Never link the file or publish the key or platform ID. This
detects a device change and does not authenticate a person. Stop and seek a
new decision if the key changes, is lost or the scope is missing. Previous
approval without these fields is insufficient for protected projects.

This scope allows only delegated preset checks, preview and supporting read
operations. A full maintenance run may stop at other phases. Updates, repairs
and fast-forward merges stay blocked. The host can download temporary Git
snapshots. The sandbox checks them without importing into target projects.

### Git-Abgleich auf allen freigegebenen Geräten / Git synchronization on all enrolled devices

Die [Owner-Entscheidung](secure-trader-owner-approval-2027-01-02.md)
gilt für alle kompatiblen Workspace-Geräte. Mac C nutzt den ersten Vertrag.
Der gemeinsame Einstieg für macOS in Bash und PowerShell 7 ist
`python3 -B scripts/secure-trader-git-sync.py --check-only` im Level-0-Quellklon.
Nach erfolgreicher Prüfung startet `python3 -B scripts/secure-trader-git-sync.py --update`
den Abgleich. Bei unbekannter Gerätebindung anhalten.

Für ein weiteres Gerät einen eigenen privaten Schlüssel wie oben verwenden.
`python3 -B scripts/secure-trader-git-sync.py --device-contract` gibt nur
einen Entwurf aus. Im Level-0-PR die Ausgabe als JSON unter
`scripts/config/secure-trader-git-sync-devices/<deviceBinding>.json` vorlegen.
Den Platzhalter durch den ausgegebenen Bindungswert ersetzen. Nur
`deviceBinding` und `approvalBindingSha256` dürfen vom ersten Vertrag
abweichen. Erst ein geprüfter Eintrag im Standardzweig wird verwendet.
Keine Gerätekennung und keinen Schlüssel kopieren. Für dieses unveränderte
Image gilt die gemeinsame Freigabe. Die Vorschau bleibt separat.

The [owner decision](secure-trader-owner-approval-2027-01-02.md)
covers all compatible workspace devices. Mac C uses the first contract.
On macOS in Bash or PowerShell 7, run
`python3 -B scripts/secure-trader-git-sync.py --check-only` from the Level 0 source.
After verification run `python3 -B scripts/secure-trader-git-sync.py --update`.
Stop if the device is unknown.

Use a separate private key as described above on each additional device.
`python3 -B scripts/secure-trader-git-sync.py --device-contract` prints a draft only.
Submit its JSON in a Level 0 PR at
`scripts/config/secure-trader-git-sync-devices/<deviceBinding>.json`.
Replace the placeholder with the reported binding. Only `deviceBinding` and
`approvalBindingSha256` may differ from the first contract. Only reviewed
records on the default branch are used. Never copy a device ID or key.
The same image approval applies. Preview remains separate.

#### Erster Gerätevertrag / First device contract

`GitSyncOnly` benötigt eine eigene Owner-Entscheidung im Level-0-Standardzweig
unter `scripts/config/secure-trader-git-sync.json`. Ohne sie stoppt der Befehl.
Der Vertrag für `PresetPreviewOnly` bleibt getrennt. Es gibt keine lokale
Erweiterung der Freigabe. Die Bindung umfasst Gerät, Ablauf, Image, Revision,
Paket, Benutzer und genau drei Projektverzeichnisse. Der Container arbeitet
offline als `adedev` mit schreibgeschütztem System. Der Host ruft GitHub über
die eigene Anmeldung ab und übergibt nur geprüfte Git-Pakete (Bundles).
Nur der Container öffnet die lokalen Projekte. Die Live-Inventur von Stage B
braucht dafür eine eigene Delegation.

Im sauberen Level-0-Quellklon unter macOS in Bash oder PowerShell 7 zuerst
`python3 -B scripts/lib/maintenance_execution_context.py git-sync --check-only`
ausführen. Erst nach gültiger Freigabe und Prüfung aller 21 Ziele
`python3 -B scripts/lib/maintenance_execution_context.py git-sync --update`
verwenden. Der zweite Befehl prüft die ganze Gruppe erneut. Er aktualisiert
zuerst die drei übergeordneten Repos. Ein fehlendes Repo darf nur in einem
freien Ziel entstehen. Ein vorhandener Standardzweig muss sauber sein und
darf nur ohne Zusammenführung eigener Änderungen vorrücken (Fast-Forward).
Keine automatischen Löschungen alter Remote-Verweise, Pushes, Reparaturen
oder Installationen. Bei Fehler anhalten. Bereits aktualisierte Repos bleiben
erhalten. Erneut prüfen und für jedes Ziel `before`, `head` und `tracking`
mit dem aktuellen GitHub-Stand vergleichen. Gleiche Commit-IDs bedeuten 0/0.

`GitSyncOnly` requires a separate owner decision on the Level 0 default branch
at `scripts/config/secure-trader-git-sync.json`. The command stops without it.
The `PresetPreviewOnly` contract stays separate. Local overrides cannot extend
approval. Approval binds the device, expiry date, image, revision, package,
user and exactly three project directories. The container runs offline as
`adedev` with a read-only system. The host uses its own GitHub credentials
and passes verified Git bundles only. Only the container opens local projects.
Stage B live inventory requires its own delegation.

In the clean Level 0 source clone on macOS, use Bash or PowerShell 7 to run
`python3 -B scripts/lib/maintenance_execution_context.py git-sync --check-only`
first. After approval and verification of all 21 targets, use
`python3 -B scripts/lib/maintenance_execution_context.py git-sync --update`.
This repeats the full check before updating the three parent repositories
first. Create a missing checkout only in a free location. Existing default
branches must be clean and allow fast-forward only. No pruning, pushes,
repairs or installations. Stop on failure. Earlier updates remain in place.
Repeat the check and compare each target's `before`, `head` and `tracking`
with GitHub. Equal commit IDs mean 0/0.
