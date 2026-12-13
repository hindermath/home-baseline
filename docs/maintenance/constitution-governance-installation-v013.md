# Constitution Governance v0.1.3 in Level 0

## Umfang / Scope

Am 13. Dezember 2026 wurde das optionale Profil
`constitution-fifteen-governance-presets` auf v0.1.3 mit Priorität 5
aktualisiert. Alle 14 anderen Registry-Einträge und das Standardprofil
blieben unverändert. Der [vorherige Stand](constitution-governance-installation-v012.md)
bleibt nachvollziehbar.

On 13 December 2026 the optional fifteen-preset profile moved to v0.1.3
at priority 5. All fourteen other registry entries and the default profile
are unchanged.

## Herkunft / Provenance

- [Produktänderung / Product PR #9](https://github.com/hindermath/spec-kit-preset-constitution-governance/pull/9)
- [Tag und Quellstand / Tag and source](https://github.com/hindermath/spec-kit-preset-constitution-governance/tree/v0.1.3) · `6086a317cefebb8dab33c63aa99e44d865cda8a5`
- [Unveränderlicher Release / Immutable release](https://github.com/hindermath/spec-kit-preset-constitution-governance/releases/tag/v0.1.3)
- [Build und Veröffentlichung / Build and publication](https://github.com/hindermath/spec-kit-preset-constitution-governance/actions/runs/49165184042)

| Datei / File | SHA-256 |
| --- | --- |
| [GitHub-Tag-Archiv / GitHub tag archive](https://github.com/hindermath/spec-kit-preset-constitution-governance/archive/refs/tags/v0.1.3.zip) | `a41b0dfe5a112137c1b776f6b1ebb0c85d4c05a3f5059f8a8cf39b10b312cfa9` |
| `constitution-governance-v0.1.3.zip` | `774e7b3db4c2e98796256d4ca669db5d8c5985f6a4a1e6d1d88d0d3e2b2c6ade` |
| `constitution-governance-v0.1.3.spdx.json` | `4e43e90c7151ff43300bd2bdb3685f35908c3fe35138c8b35084b20093f76a55` |
| `SHA256SUMS` | `aaf54972b62b272d3355603906001b9ded9882a70977377b0b82d2ab71a269e5` |

Die ZIP-Dateien sind unterschiedlich verpackt. Alle 28 Dateien stimmen
in beiden Archiven, im Git-Commit und in der Installation bytegenau überein.
Die Prüfung umfasste Pfade, Prüfsummen, die Software-Stückliste (SPDX 2.3)
und den Herkunftsnachweis für das Release-ZIP mit Workflow, Tag und Commit.
Die [Quellenliste](preset-source-lock.json) bindet das Tag-Archiv.
Die [Installationsliste](preset-installed-lock.json) bindet Registry,
Manifest und Paketinhalt.

Both archives package the same 28 files differently. Every file matched the
tagged commit and installed copy byte for byte. Checks covered paths,
checksums, the SPDX 2.3 software bill of materials and the release ZIP
attestation against workflow, tag and commit. The source lock pins the tag
archive. The installed lock covers registry, manifest and payload.

## Prüfung auf macOS / Verification on macOS

Nach `--check-only` und `--dry-run` wurde das geprüfte Tag-Archiv mit
Spec Kit in einer getrennten Level-0-Kopie installiert. Paket und Registry
wurden übernommen. Die Matrix stimmt für 15 von 15 Presets. `list`, `info`
und `resolve` fanden Version, Entwurf und zusammengesetzte Verfassungsvorlage.

Der [Routing-Test](../../scripts/tests/test-model-routing-installation.ps1)
verwendet den ausgelieferten Katalog ohne Ergänzungen. Der installierte
Runner akzeptiert die vier Befehle und lehnt das Fehlen von `presetId`,
`fallbackPolicy` oder `defaultRole` jeweils ab. 43 Produkttests bestanden,
vier Windows-Tests wurden ausgelassen. 58 Routing-Prüfungen und neun
Paritätstests bestanden. Der Nachweis umfasst keinen neuen
[Szenario-A-Lauf](../runbooks/preset-e2e/scenario-a-integration.md).
Home Sync verteilt nur die im Manifest als `homeRuntime` ausgewiesenen
Dateien. Die Installation bleibt im Quellklon.

After the read-only check and preview, Spec Kit installed the verified tag
archive in an isolated Level 0 copy. The package and registry were transferred.
All 15 matrix entries matched. Listing, inspection and resolution confirmed
the version, draft and composed template. The runner accepted the four commands
using the shipped catalog and rejected each missing required field. The local
run passed 43 product tests, 58 routing checks and nine parity tests. Four
Windows tests were skipped. This evidence does not repeat Scenario A.
Home sync distributes manifest-selected runtime files only. The preset
installation stays in the source checkout.
