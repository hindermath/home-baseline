# Freigabe des Secure-Trader-Transportpakets / Secure Trader transport package approval

## Deutsch

Am 30. November 2026 hat der Workspace-Owner nach Vorlage der Image-ID das
native ARM64-Image (Profil `all`) für die lokale Aktivierung und den
Ein-Kommando-Wartungslauf freigegeben. Anschließend hat er ausdrücklich die
Neubindung des zentralen Vertrags in einem separaten PR genehmigt. Die
Freigabe erteilt keine Erlaubnis zum Rollout auf andere Geräte.

- Image-ID: `sha256:1fc6d2694a587477f99aa089f5dd45508b2bcc7aae91f605cfa316bdc1dc087d`
- Sandbox-Build-Basis: `69d367bb4499e2e491107815837dd6cbf1421279`
- Gebundener Home-Baseline-Commit: `b041a4734b7e2220e128ae9075af7b48fc37efca`
- SHA-256-Paketfingerabdruck: `23726ae059dcb668df2f682e0202899aeae85da906282f298866a88b68e89822`
- Ablaufdatum: unverändert 31. Dezember 2026 UTC.

Der Code stammt aus [Home Baseline PR #397](https://github.com/hindermath/home-baseline/pull/397).
Der ARM64-Build und die CycloneDX-SBOM-Erstellung waren erfolgreich. Der
Offline-Test bestätigte den Fingerabdruck der 173 Paketdateien, die für den
Sandbox-Benutzer schreibgeschützte Referenzquelle, den Non-root-Benutzer,
fehlende effektive Linux-Capabilities und `no-new-privileges`. Der reguläre
Preflight prüft danach die tatsächlich gestartete Sandbox mit ihren
freigegebenen Mounts. Containername, Benutzer, Quellpfad und Mounts bleiben
unverändert. GitHub-Zugangsdaten bleiben auf dem Host.

Diese Entscheidung ist keine Freigabe durch CISO, ISB oder KIB. Andere Geräte
werden nicht automatisch aktualisiert. Nach Übernahme des zentralen Vertrags
benötigen sie ein dazu passendes Image und gegebenenfalls eine eigene lokale
Freigabe. Die [vorherige Freigabe](secure-trader-owner-approval-2026-11-26.md)
bleibt als historischer Nachweis unverändert.

## English

On November 30, 2026, after being shown the image ID, the workspace owner
approved the native ARM64 image (`all` profile) for local activation and the
one-command maintenance run. The owner then explicitly approved rebinding the
central contract in a separate PR. This decision does not authorize rollout
to other devices.

- Image ID: `sha256:1fc6d2694a587477f99aa089f5dd45508b2bcc7aae91f605cfa316bdc1dc087d`
- Sandbox build base: `69d367bb4499e2e491107815837dd6cbf1421279`
- Bound Home Baseline commit: `b041a4734b7e2220e128ae9075af7b48fc37efca`
- Package SHA-256: `23726ae059dcb668df2f682e0202899aeae85da906282f298866a88b68e89822`
- Expiry: unchanged, December 31, 2026 UTC.

The code is from [Home Baseline PR #397](https://github.com/hindermath/home-baseline/pull/397).
The ARM64 build and CycloneDX SBOM generation succeeded. The offline test
confirmed the fingerprint for all 173 package files, the reference source
being read-only for the sandbox user, non-root execution, no effective Linux
capabilities, and `no-new-privileges`. The regular preflight then checks the
running sandbox and its approved mounts. The container name, user, source
path and mounts stay unchanged. GitHub credentials stay on the host.

This decision is not CISO, ISB or KIB approval. Other devices are not updated
automatically. After adopting the central contract, they require a matching
image and, where needed, separate local approval. The
[previous approval](secure-trader-owner-approval-2026-11-26.md) remains
unchanged as historical evidence.
