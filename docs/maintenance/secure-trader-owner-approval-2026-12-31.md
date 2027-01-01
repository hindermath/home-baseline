# Secure Trader · Vertragsbindung / Contract binding

Der Workspace-Owner hat am 26. Dezember 2026 das unten genannte ARM64-Image
für das freigegebene Gerät und die drei bestehenden Mounts bis einschließlich
31. Januar 2027 UTC freigegeben. Am 1. Januar 2027 hat er für PR #456 genau
diesen Umfang einschließlich des unten gebundenen Wartungspakets bestätigt.
Der Auftrag vom 31. Dezember zur Vertragsänderung und zum Vorschlag des
15er-Profils per Pull Request in 21 Repositories ist davon getrennt.
Diese Bestätigung erlaubt weder Rollout noch Merges in den Zielprojekten.

On December 26, 2026 the workspace owner approved the ARM64 image below on
the approved device with the three existing mounts through January 31, 2027
UTC inclusive. On January 1, 2027 the owner confirmed exactly this scope
including the maintenance package below for PR #456. The December 31 request
to update the contract and propose the 15-preset profile via pull requests
in 21 repositories is separate. This confirmation authorizes neither a
rollout nor merges in the target projects.

- [Image-Build / Image build](https://github.com/hindermath/absdd-image-sandbox/commit/d27b2f5a746705601652627b42e3d033a3c2076e)
- Image-ID / Image ID: `sha256:5668724ec04731816a29434f81d18a1394933674cf29e4e5b70f61cd2cca2572`
- [Wartungsquelle / Maintenance source](https://github.com/hindermath/home-baseline/pull/442) `14aef8d6ee7aa7b6aab0a813e878450f324aa2a9`
- Paket / Package (176 Dateien / files, SHA-256): `b48a9815d997002c113b49da8b9f7c82c8dbb10edfb2e4a7899ca665c34d51a3`
- CycloneDX (28 897 Komponenten / components, SHA-256): `92ccd5dabd5c4f05c32a60d0a653600bc9f9f2aee9e98ed6b9414fedea338545`

## Prüfumfang / Verification scope

Die Offline-Probe im Dezember lief als `adedev` ohne Root-Rechte, ohne
wirksame Linux-Zusatzrechte und mit gesperrtem Privilegiengewinn.
`/opt/home-baseline` und alle 176 gebundenen Dateien waren für diesen
Benutzer schreibgeschützt. `match: false` verglich den Neubau mit dem
[damaligen Vertrag](https://github.com/hindermath/home-baseline/blob/8f9de628e2c9a97d87e55e7c006728f0caaf6c68/scripts/config/maintenance-execution-contexts.json)
für das Vorgänger-Image `624c3bfb`. Der spätere Worker mit dem oben genannten
Image bestätigte die drei vereinbarten Projekt-Mounts.

Am 1. Januar 2027 um 15:17:13 UTC lief eine eigene Probe desselben Images
mit `--read-only`, ohne Netzwerk und ohne Projekt-Mounts. Der Kernel meldete
`/` und `/opt/home-baseline` als schreibgeschützt (Root-Mount `ro`,
`statvfs` mit `ST_RDONLY`). Schreibversuche unter
`/` und im Benutzerordner scheiterten mit `EROFS`. Separate Mounts wie
`/tmp` blieben beschreibbar. Podman meldete für beide Instanzen
`ReadonlyRootfs=true`. Das Original blieb gestoppt. Die Probe belegt weder
den Kernelzustand im Dezember noch eine erneute Prüfung der Projekt-Mounts.
Die Owner-Entscheidung ersetzt keine Freigabe durch CISO, ISB oder KIB.

The December offline probe ran as non-root `adedev` with no effective
capabilities and no new privileges. The user could not write to
`/opt/home-baseline` or any of the 176 bound files. The `match: false`
result compared the new build with the previous contract linked above
for image `624c3bfb`. A later worker using the image listed here confirmed
the three agreed project mounts.

On January 1, 2027 at 15:17:13 UTC a separate probe used the same image
with `--read-only`, no network and no project mounts. The kernel reported
`/` and `/opt/home-baseline` as read-only (root mount `ro`,
`statvfs` with `ST_RDONLY`). Write attempts under `/` and
the user home failed with `EROFS`. Separate mounts such as `/tmp` stayed
writable. Podman reported `ReadonlyRootfs=true` for both instances.
The original stayed stopped. This probe cannot establish the December
kernel state or revalidate the three project mounts. Owner approval does
not replace sign-off by the security or AI governance roles (CISO, ISB or KIB).

Lokaler Messbericht / Local measurement record (`runtime.json`, SHA-256)
`3ca943cf52d8ce6d816cd182496863e0fd9da580eaccda8d8783a86d1536df52`

## Grenzen der Wartung / Maintenance limits

Vor Projektzugriff Uhr, Image, Benutzer, Mounts und schreibgeschütztes
Wartungspaket prüfen. Die eingebettete Matrix ist älter. Die delegierte
Phase `preset-profiles` bleibt für Prüfung, Vorschau und Reparatur gesperrt
(`PresetMatrixDrift`), bis ein freigegebenes Paket mit übereinstimmendem
Katalog und passenden Matrizen vorliegt. Für den separaten Vorschlag die [Zielmatrix](https://github.com/hindermath/home-baseline/blob/ce2b87c454a83a75fa698f2ef21527e8ab353dc0/scripts/config/spec-kit-constitution-governance-presets.json)
und die [Archivprüfsummen](https://github.com/hindermath/home-baseline/blob/ce2b87c454a83a75fa698f2ef21527e8ab353dc0/docs/maintenance/preset-source-lock.json)
gesondert an den geprüften Stand von [PR #455](https://github.com/hindermath/home-baseline/pull/455)
binden. Das Wartungspaket unverändert lassen. Zugangsdaten bleiben auf dem Host.

Before project access check the clock, image, user, mounts and read-only
maintenance package. The embedded matrix is older. Delegated `preset-profiles`
checks, previews and repairs stay blocked (`PresetMatrixDrift`) until an
approved package has a matching catalog and matrices. For the separate
proposal, bind the target matrix and archive digests separately to the reviewed revision
of PR #455 linked above. Preserve the maintenance package unchanged.
Provider credentials stay on the host.

[Vorherige Freigabe / Previous approval](secure-trader-owner-approval-2026-12-22.md)
