# Secure Trader · Offline-Wartung / Offline maintenance

Am 1. Januar 2027 hat der Workspace-Owner genau das unten aufgeführte
ARM64-Image (Profil `all`) mit dem genannten Wartungspaket auf dem bisher
freigegebenen Mac bis einschließlich 31. Januar 2027 UTC bestätigt.
Die Entscheidung erlaubt den gesicherten Wechsel unter Erhalt des alten
Containers und nur die schreibfreie Prüfung und Vorschau für die 21 Ziele.
Reparatur in echten Projekten, Rollout und zusätzliche Rollenfreigaben sind
davon ausgeschlossen. Die [vorige Freigabe](secure-trader-owner-approval-2026-12-31.md)
bleibt als historischer Nachweis erhalten.

On January 1, 2027 the workspace owner approved this exact ARM64 image
(profile `all`) and maintenance package for the existing approved Mac
through January 31, 2027 UTC inclusive. The decision covers a controlled
switch retaining the old container and only read-only checks and preview
for 21 targets. It excludes live repair, rollout and additional role approvals.
The [previous approval](secure-trader-owner-approval-2026-12-31.md) remains
historical evidence.

## Bindung / Scope

- [Image-PR / Image PR](https://github.com/hindermath/absdd-image-sandbox/pull/177)
  und [Prüfbericht / test record](https://github.com/hindermath/absdd-image-sandbox/blob/4475fc6b12ad84eb26fc19a1e2edd07f8986401f/docs/security/agent-session-log/2027-01-01-offline-repair.md)
- Image-ID / Image ID `sha256:f35afcf39034eb460c580f60528a007b32a48d9367c4d9eef2751a9dbaf5f87d`
- [Wartungsquelle / Maintenance source](https://github.com/hindermath/home-baseline/pull/459) `8c0dbe51b85a57df30277e133ac79ea6e7766fbf`
- Paket / Package (183 Dateien / files, SHA-256) `06a18d387d0dedad43697aceb16550ebb1cadea0983ea7505be82e3b0878b939`
- CycloneDX (28 319 Komponenten / components, SHA-256) `a155cfe676e339c776bf8f3a972b2898f33bbe3c30d3ab4b48a65a7d9849e246`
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
