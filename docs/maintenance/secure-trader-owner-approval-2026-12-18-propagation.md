# Freigabe des Wartungspakets / Maintenance package approval

Am 18. Dezember 2026 hat der Workspace-Owner nach Vorlage der Image-ID,
Revision und Paketprüfsumme die zentrale Bindung, den ABS-DD-Lock und die
lokale Aktivierung auf diesem Mac für die 21 Secure-Trader-Ziele genehmigt.
Die drei Workspace-Mounts bleiben unverändert. Zugangsdaten bleiben auf
dem Host. Die Freigabe endet am 31. Dezember 2026 UTC.

On December 18, 2026, after reviewing the image ID, revision and package
digest, the workspace owner approved the central binding, ABS-DD lock
and local activation on this Mac for the 21 Secure Trader targets.
The three workspace mounts stay unchanged. Credentials stay on the host.
Approval expires on December 31, 2026 UTC.

- Image-ID / Image ID (ARM64, all): `sha256:432b0091feedbd8d8d47c1d169db602424361537090e64940e391aa09e49ba7c`
- ABS-DD-Basis / Build base: `8fc16e0cc098bc432ff6d0da9443a54b9b3c1a03`
- [Home Baseline PR #430](https://github.com/hindermath/home-baseline/pull/430): `259eb5e782c87fe73b4cf6d529ec5db6112ada06`
- Paket / Package (176 files, SHA-256): `e65fc6974d6234ef032a9c5dcaf2035e0efd28992976640aa8e48fbe851dd689`
- CycloneDX (28 897 Komponenten / components, SHA-256): `da90c3056ea3c917b4a58d5cbb698eb07857e7cdd194e732f04bea4cf79a8e6c`

Offline geprüft wurden Paket, Revision, schreibgeschützte Quelle,
Non-root-Benutzer, fehlende effektive Capabilities und NoNewPrivs.
Vor Projektzugriff sind VM-Uhr und Container-Preflight zu prüfen.
Keine Freigabe für weitere Geräte oder durch CISO, ISB oder KIB.

Offline checks verified the package, revision, read-only source,
non-root user, zero effective capabilities and NoNewPrivs. Check the VM
clock and container preflight before project access. This approval does
not extend to other devices or represent CISO, ISB or KIB approval.

[Vorherige Freigabe / Previous approval](secure-trader-owner-approval-2026-12-18.md)
