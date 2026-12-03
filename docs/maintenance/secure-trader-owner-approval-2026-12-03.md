# Freigabe des Secure-Trader-Wartungspakets / Secure Trader maintenance package approval

## Deutsch

Am 3. Dezember 2026 hat der Workspace-Owner nach Vorlage der exakten
Image-ID die zentrale Vertragsbindung und die lokale Aktivierung dieses
nativen ARM64-Images (Profil `all`) freigegeben. Die Entscheidung
autorisiert weder den Paketrollout in die Projekt-Repos noch die Aktivierung
auf anderen Geräten.

- Image-ID: `sha256:839399efcfe2a1f5cbd6d0e6167cfdffd4053b4b88c82f454e4f9d749f739d86`
- Sandbox-Build-Basis: `69d367bb4499e2e491107815837dd6cbf1421279`
- Home-Baseline-Commit: `efe7cd80a94527bc310826e3306e7296237f9a05`
- SHA-256-Paketfingerabdruck: `c8f2a451125db03ba6e8346892c6dab4b9b35e5f7d85bda8693b0c2eca36bdea`
- Ablaufdatum: unverändert 31. Dezember 2026 UTC.

Der Paketstand stammt aus [Home Baseline PR #400](https://github.com/hindermath/home-baseline/pull/400).
Der ARM64-Build und die CycloneDX-SBOM-Erstellung waren erfolgreich.
Der Offline-Test bestätigte den Fingerabdruck der 175 Paketdateien, die
schreibgeschützte Referenzquelle, den Non-root-Benutzer, keine effektiven
Linux-Capabilities und `no-new-privileges`. Vor der lokalen Aktivierung
sind die Uhr der Podman-VM und anschließend der laufende Container per
Preflight zu prüfen. Containername, Benutzer, Quellpfad und Mounts bleiben
unverändert. GitHub-Zugangsdaten bleiben auf dem Host.

Das ist keine Freigabe durch CISO, ISB oder KIB. Die
[vorherige Freigabe](secure-trader-owner-approval-2026-11-30.md) bleibt
unverändert als historischer Nachweis.

## English

On December 3, 2026, after being shown the exact image ID, the workspace
owner approved updating the central contract and activating this native
ARM64 image locally (`all` profile). This decision authorizes neither a
package rollout to project repositories nor activation on other devices.

- Image ID: `sha256:839399efcfe2a1f5cbd6d0e6167cfdffd4053b4b88c82f454e4f9d749f739d86`
- Sandbox build base: `69d367bb4499e2e491107815837dd6cbf1421279`
- Home Baseline commit: `efe7cd80a94527bc310826e3306e7296237f9a05`
- Package SHA-256: `c8f2a451125db03ba6e8346892c6dab4b9b35e5f7d85bda8693b0c2eca36bdea`
- Expiry: unchanged, December 31, 2026 UTC.

The package comes from [Home Baseline PR #400](https://github.com/hindermath/home-baseline/pull/400).
The ARM64 build and CycloneDX SBOM generation succeeded. The offline test
confirmed the fingerprint for all 175 package files, the read-only reference
source, a non-root user, no effective Linux capabilities, and
`no-new-privileges`. Check the Podman VM clock before local activation and
then run preflight against the running container. The container name, user,
source path and mounts stay unchanged. GitHub credentials stay on the host.

This decision is not CISO, ISB or KIB approval. The
[previous approval](secure-trader-owner-approval-2026-11-30.md) remains
unchanged as historical evidence.
