# Secure Trader – allgemeine Git-Freigabe / General Git approval

## Entscheidung vom 2. Januar 2027 / Decision of January 2, 2027

Der Workspace-Owner hat am 2. Januar 2027 die zentrale Bindung, den
[ABS-DD-Lock](https://github.com/hindermath/absdd-image-sandbox/pull/178)
und die Aktivierung dieses exakten Images auf allen kompatiblen Geräten
des Workspace ausdrücklich genehmigt. Mac C ist der erste Einsatzort.
Die Freigabe
gilt bis einschließlich 31. Januar 2027 UTC. Sie umfasst nur den Git-Abgleich
der 21 registrierten Ziele. Der Host lädt Git-Pakete mit seiner eigenen
Anmeldung. Nur die Sandbox öffnet die lokalen Projekte. Sie prüft alle
Ziele vor dem ersten Import, zieht saubere Standardzweige per Fast-Forward
nach und darf fehlende Repos nur in freien Pfaden anlegen. Bei Abweichungen
anhalten und die lokale Arbeit erhalten.

Das System läuft offline mit schreibgeschütztem Root-Dateisystem, ohne
zusätzliche Rechte und mit genau den drei unten genannten beschreibbaren
Projektverzeichnissen. Push, Reset, Stash, Zweigwechsel und Preset-Reparatur
sind ausgeschlossen. Die [Vorschau](secure-trader-owner-approval-2027-01-01.md)
bleibt separat. Diese Entscheidung erteilt keine weitere Rollenfreigabe.

On January 2, 2027, the workspace owner explicitly approved the central
binding, the [ABS-DD lock](https://github.com/hindermath/absdd-image-sandbox/pull/178)
and activation of this exact image on all compatible workspace devices
through January 31, 2027 UTC inclusive. Mac C is the first deployment.
This covers Git synchronization for the 21 registered targets only.
The host downloads Git bundles with its own credentials. Only the sandbox
opens local projects. It checks all targets before importing any bundle,
fast-forwards clean default branches and may provision missing repositories
only in free paths. Stop on any mismatch and preserve local work.

The system runs offline with a read-only root filesystem, no extra privileges
and exactly the three writable project directories below. Push, reset, stash,
branch switching and preset repair are excluded. The [preview decision](secure-trader-owner-approval-2027-01-01.md)
remains separate. No additional role approvals are granted.

## Geräte / Devices

Jedes Gerät braucht einen eigenen lokal geschützten Schlüssel und einen
eigenen registrierten Bindungswert. Unter dieser Entscheidung dürfen für
weitere Geräte nur der Bindungswert und die davon abhängige Prüfsumme
abweichen. Das erfordert keine erneute Freigabe desselben Images.
Bei geändertem Image, Paket, Umfang oder Ablauf ist eine neue Entscheidung
erforderlich. Die aktuelle Geräteprüfung unterstützt macOS.

Each device needs its own protected local key and a registered binding.
Only the device binding and its dependent checksum may differ between
devices under this decision. The same image needs no repeat approval.
A change of image, package, scope or expiry requires a new decision.
The current device check supports macOS.

## Host und Image / Host and image

Die feste Git-Revision gilt für die Quelle im Image. Die Prüfung läuft
dort unter `/opt/home-baseline`. Der Host verwendet den aktuellen geprüften
Level-0-Standardzweig mit dieser Entscheidung. Alle 183 Paketdateien müssen
denselben Prüfwert ergeben. Die Geräteauswahl läuft nur auf dem Host.
Vor Verwendung die Datei `scripts/secure-trader-git-sync.py` mit dem
Standardzweig und dem folgenden SHA-256-Wert vergleichen.

The fixed revision applies to the source inside the image. The check runs
there under `/opt/home-baseline`. The host uses the current reviewed Level 0
default branch with this decision. The 183 files must produce the same package
digest. Device selection runs only on the host. Before use, compare
`scripts/secure-trader-git-sync.py` with the default branch and the SHA-256
digest below.

```text
Host-CLI SHA-256: 79f3a865a374b6bb2229aeb1b02bfde1bc7783f50e5ede168ffd2bca119322d7
```

## Bindung / Binding

- [Vertrag / Contract](../../scripts/config/secure-trader-git-sync.json) `GitSyncOnly`, `OwnerApproved`, `2027-01-31` UTC
- Linux ARM64, Profil / profile `all`, `adedev`, `absdd-git-sync`
- Image `sha256:6359e285ab5637bfb21cb9fdf973a15b0e4a5dc2be0fc37857cab2c08d044130`
- [Level 0](https://github.com/hindermath/home-baseline/pull/462) `e79c49e8da6ab80f7cd86d19f5b1a15be36abf45` in `/opt/home-baseline`
- Paket / Package (183 files, SHA-256) `ea2dd112aab42486b23cfec38b941c5257de7f0d39864b45f530d81b195150ab`
- Erste Gerätebindung / First device binding (Mac C) `343df2e061f846cc77248f74896a864796d637745e1e66592d43ec5c961e1684`
- CycloneDX 1.7 (28 333 Komponenten / components, SHA-256) `a1aa5b8e26eede725a24aa27244c5a707684a0b6b3dcb37146e34a2e73389d5f`

| Host relativ zum Home-Verzeichnis / Host relative to home | Container |
|---|---|
| `SecureCaseTrackerProjects` | `/secure-case-tracker-projects` |
| `SecureOrderDeskProjects` | `/secure-order-desk-projects` |
| `SecureServiceHarvesterProjects` | `/secure-service-harvester-projects` |

[Prüfung und Ausführung / Checks and operation](container-delegation-2026-09-20.md)
