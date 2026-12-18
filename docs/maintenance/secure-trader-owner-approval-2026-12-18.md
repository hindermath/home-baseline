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

- Image-ID / Image ID (ARM64, all): `sha256:e86e0e859019b86ae49fef888d0ab4075e65b6824e55e87a7054a9e10f583a25`
- ABS-DD-Basis / Build base: `7648ebc173574332d3e5d87f9458e50c456bc64b`
- [Home Baseline PR #428](https://github.com/hindermath/home-baseline/pull/428): `1ceb3d9827233762c94ceb8c18f6b77093536bc2`
- Paket / Package (176 files, SHA-256): `30df5bd0ea996b655a25d352c549f9f827e4ba39e933ee223e563305e07b2dba`
- CycloneDX (28 897 Komponenten / components, SHA-256): `cc2a77dd2b5b1d4c3e67327c902ecef3c6bf9a8f4225cf86c65404e3d1b58a53`

Offline geprüft wurden Paket, Revision, schreibgeschützte Quelle,
Non-root-Benutzer, fehlende effektive Capabilities und NoNewPrivs.
Vor Projektzugriff sind VM-Uhr und Container-Preflight zu prüfen.
Keine Freigabe für weitere Geräte oder durch CISO, ISB oder KIB.

Offline checks verified the package, revision, read-only source,
non-root user, zero effective capabilities and NoNewPrivs. Check the VM
clock and container preflight before project access. This approval does
not extend to other devices or represent CISO, ISB or KIB approval.

[Vorherige Freigabe / Previous approval](secure-trader-owner-approval-2026-12-03.md)
