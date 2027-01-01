# Secure Trader · Offline-Wartung / Offline maintenance

Am 1. Januar 2027 hat der Workspace-Owner genau das unten aufgeführte
ARM64-Image (Profil `all`) mit dem genannten Wartungspaket auf dem bisher
freigegebenen Mac bis einschließlich 31. Januar 2027 UTC bestätigt.
Die Entscheidung erlaubt den gesicherten Wechsel unter Erhalt des alten
Containers und nur die schreibfreie Prüfung und Vorschau für die 21 Ziele.
Reparatur in echten Projekten, Rollout und zusätzliche Rollenfreigaben sind
davon ausgeschlossen. Die [vorige Freigabe](secure-trader-owner-approval-2026-12-31.md)
bleibt als historischer Nachweis erhalten. Der Zwischenstand mit Image
`f35afcf3` wurde nicht aktiviert. Der Owner hat den Neubau separat bestätigt.

Der Modus `PresetPreviewOnly` sperrt Änderungen und Reparaturen. Die
Prüfung liest die bestätigten Git-Stände ohne Import ins Projekt. Für die
Geräteprüfung berechnet der Mac einen Vergleichswert mit einem privaten
Zufallsschlüssel und der Gerätekennung. Beide bleiben auf diesem Mac.
Fehlt der Schlüssel oder stimmt der Wert nicht, stoppt die Delegation.

On January 1, 2027 the workspace owner approved this exact ARM64 image
(profile `all`) and maintenance package for the existing approved Mac
through January 31, 2027 UTC inclusive. The decision covers a controlled
switch retaining the old container and only read-only checks and preview
for 21 targets. It excludes live repair, rollout and additional role approvals.
The [previous approval](secure-trader-owner-approval-2026-12-31.md) remains
historical evidence. Image `f35afcf3` was never activated. The owner
confirmed the new build separately.

`PresetPreviewOnly` blocks updates and repairs. Checks read verified Git
snapshots without importing them into projects. The Mac computes a device
binding from a private random key and its hardware identifier. Both stay on
this Mac. Delegation stops on a missing key or a mismatch.

## Bindung / Scope

- [Image-PR / Image PR](https://github.com/hindermath/absdd-image-sandbox/pull/177)
  und [Prüfbericht / test record](https://github.com/hindermath/absdd-image-sandbox/blob/f894d666d40667b46543112910d961bbd3ebfa1b/docs/security/agent-session-log/2027-01-01-offline-repair.md)
- Image-ID / Image ID `sha256:e42fee34718898334092d3fd244c8682d2acdb8df4cf2f766e9760a553ede019`
- [Wartungsquelle / Maintenance source](https://github.com/hindermath/home-baseline/pull/461) `4e82a9c29ccd0075b49626303c4b95c6ce7005f8`
- Paket / Package (183 Dateien / files, SHA-256) `a1b6e82c7be22b75d20ff92088a079450b087110e9bb3070e58fc2d1f9cc79ee`
- CycloneDX (28 333 Komponenten / components, SHA-256) `095102c6bb8a897fb2eee6d6d55cd9ae55acceaa4993d9aee971ec4be59ee15c`
- Container `absdd-image-sandbox_ade_1`, Benutzer / user `adedev`, Quelle / source `/opt/home-baseline`
- Drei unveränderte Einbindungen / three unchanged mounts
  - `SecureCaseTrackerProjects` → `/secure-case-tracker-projects`
  - `SecureOrderDeskProjects` → `/secure-order-desk-projects`
  - `SecureServiceHarvesterProjects` → `/secure-service-harvester-projects`

## Prüfung / Verification

Die isolierte Probe ohne Netzwerk oder Projektordner bestätigte den
Schreibschutz des Root-Dateisystems und des Pakets, eine Benutzer-ID ungleich
null, keine wirksamen Linux-Zusatzrechte und gesperrten Privilegiengewinn.
Nur die Testkopie wurde repariert. Danach stimmten 15 Presets, alle
Agentenzuordnungen und Ausführungsrechte. Die Aktivierung und die Ergebnisse
der 21 Zielprüfungen benötigen eigene Betriebsnachweise.

The isolated test without network or project mounts confirmed a read-only
root and package, non-root user, no effective capabilities and no privilege
gain. Only a fixture was repaired. All 15 presets, agent registrations and
executable bits matched afterwards. Activation and the 21 target checks
require separate operational evidence.
