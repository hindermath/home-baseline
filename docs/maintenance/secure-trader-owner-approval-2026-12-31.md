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

Die dokumentierte Vorprüfung dieses Images bestätigte den Benutzer
`adedev` ohne Root-Rechte, keine wirksamen Linux-Zusatzrechte, die Sperre
neuer Privilegien, ein schreibgeschütztes Dateisystem für das eingebettete
Paket, alle 176 Dateibindungen und die drei vereinbarten Projekt-Mounts.
Für PR #456 wurden die vorhandenen Nachweise geprüft. Es gab keinen neuen
Live-Test. Die Owner-Entscheidung ersetzt keine formelle Sicherheitsfreigabe
durch CISO, ISB oder KIB.

The recorded preflight of this image confirmed non-root user `adedev`,
no effective capabilities, no new privileges, a read-only filesystem for
the embedded package, all 176 file bindings and the three agreed project
mounts. PR #456 checked existing records without a new live run. The owner
decision does not replace formal sign-off by the security or AI governance
roles (CISO, ISB or KIB).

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
proposal, bind
the target matrix and archive digests separately to the reviewed revision
of PR #455 linked above. Preserve the maintenance package unchanged.
Provider credentials stay on the host.

[Vorherige Freigabe / Previous approval](secure-trader-owner-approval-2026-12-22.md)
