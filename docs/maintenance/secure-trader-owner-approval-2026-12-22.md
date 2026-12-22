# Freigabe des Wartungspakets / Maintenance package approval

Am 22. Dezember 2026 hat der Workspace-Owner die unten genannte Image-ID,
die zentrale Vertragsbindung, den ABS-DD-Lock und die lokale Aktivierung
auf diesem Mac für die 21 Secure-Trader-Ziele genehmigt. Die drei
Workspace-Mounts bleiben unverändert. Zugangsdaten bleiben auf dem Host.
Die Freigabe endet am 31. Dezember 2026 UTC.

On December 22, 2026 the workspace owner approved this image identity,
the central binding, ABS-DD lock and local activation on this Mac for
the 21 Secure Trader targets. The same three workspace mounts apply.
Credentials stay on the host. Approval expires on December 31, 2026 UTC.

- Image-ID / Image ID (ARM64, all) `sha256:624c3bfb420586fd363b9674bd7e1419e495742a0cae2bb9d46ac4b4d58be230`
- ABS-DD-Basis / Build base `c15117e11a5ad62aeea81f336a8bfa38ee7903af`
- [Home Baseline PR #442](https://github.com/hindermath/home-baseline/pull/442) `14aef8d6ee7aa7b6aab0a813e878450f324aa2a9`
- Paket / Package (176 files, SHA-256) `b48a9815d997002c113b49da8b9f7c82c8dbb10edfb2e4a7899ca665c34d51a3`
- CycloneDX (28897 Komponenten / components, SHA-256) `822f65b488ca6adfba89b78c105c1016f2452091e2ef6f3f8fb3c4f436b380a3`

Im isolierten Test waren die Paketdateien und die Revision korrekt.
Die Quelle war schreibgeschützt. Der Benutzer hatte keine Root-Rechte
und keine effektiven Capabilities. NoNewPrivs war aktiv. Vor Zugriff
auf Projekte sind VM-Uhr und Container-Preflight zu prüfen. Die Freigabe
gilt nur für dieses Gerät und ersetzt keine formelle Sicherheitsfreigabe.

The offline test verified package files, source revision, read-only
source, non-root execution, zero effective capabilities and NoNewPrivs.
Check the VM clock and the container preflight before project access.
Approval is device-specific and does not grant formal security sign-off.

[Vorherige Freigabe / Previous approval](secure-trader-owner-approval-2026-12-18-propagation.md)
