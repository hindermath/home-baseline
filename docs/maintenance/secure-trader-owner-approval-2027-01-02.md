# Secure Trader auf Mac C / Secure Trader on Mac C

## Entscheidung vom 2. Januar 2027 / Decision of January 2, 2027

Der Workspace-Owner hat am 2. Januar 2027 die zentrale Bindung, den
[ABS-DD-Lock](https://github.com/hindermath/absdd-image-sandbox/pull/178)
und die lokale Aktivierung für Mac C ausdrücklich genehmigt. Die Freigabe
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
and local activation on Mac C through January 31, 2027 UTC inclusive.
This covers Git synchronization for the 21 registered targets only.
The host downloads Git bundles with its own credentials. Only the sandbox
opens local projects. It checks all targets before importing any bundle,
fast-forwards clean default branches and may provision missing repositories
only in free paths. Stop on any mismatch and preserve local work.

The system runs offline with a read-only root filesystem, no extra privileges
and exactly the three writable project directories below. Push, reset, stash,
branch switching and preset repair are excluded. The [preview decision](secure-trader-owner-approval-2027-01-01.md)
remains separate. No additional role approvals are granted.

## Bindung / Binding

- [Vertrag / Contract](../../scripts/config/secure-trader-git-sync.json) `GitSyncOnly`, `OwnerApproved`, `2027-01-31` UTC
- Linux ARM64, Profil / profile `all`, `adedev`, `absdd-git-sync-mac-c`
- Image `sha256:6359e285ab5637bfb21cb9fdf973a15b0e4a5dc2be0fc37857cab2c08d044130`
- [Level 0](https://github.com/hindermath/home-baseline/pull/462) `e79c49e8da6ab80f7cd86d19f5b1a15be36abf45` in `/opt/home-baseline`
- Paket / Package (183 files, SHA-256) `ea2dd112aab42486b23cfec38b941c5257de7f0d39864b45f530d81b195150ab`
- Gerätebindung / Device binding `343df2e061f846cc77248f74896a864796d637745e1e66592d43ec5c961e1684`
- CycloneDX 1.7 (28 333 Komponenten / components, SHA-256) `a1aa5b8e26eede725a24aa27244c5a707684a0b6b3dcb37146e34a2e73389d5f`

| Host relativ zum Home-Verzeichnis / Host relative to home | Container |
|---|---|
| `SecureCaseTrackerProjects` | `/secure-case-tracker-projects` |
| `SecureOrderDeskProjects` | `/secure-order-desk-projects` |
| `SecureServiceHarvesterProjects` | `/secure-service-harvester-projects` |

[Prüfung und Ausführung / Checks and operation](container-delegation-2026-09-20.md)
