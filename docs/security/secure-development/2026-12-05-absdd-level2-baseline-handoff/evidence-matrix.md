# ABS-DD-Sandbox als Level-2-Baseline · Quellenabgleich 2026-12-05

## Gebundener Befund / Bound observation

- **Quelle / Source** [ABS-DD am verifizierten Commit `69d367bb4499e2e491107815837dd6cbf1421279`](https://github.com/hindermath/absdd-image-sandbox/commit/69d367bb4499e2e491107815837dd6cbf1421279).
- **Image** `localhost/absdd-image-sandbox_ade:latest`, lokale gekürzte Image-ID
  `9faa59f0483e`, Profil `all`, Plattform `linux/arm64` in einer Podman-VM
  auf macOS. OCI-Registry-Digest und erneute Live-Image-Verifikation `Open`.
- **Belegter Einsatz / Evidenced use** Der lokale Sitzungsbericht
  `docs/security/agent-session-log/2026-12-04-0834-sandbox-build.md` im
  ABS-DD-Checkout dokumentiert Build und anschließenden lokalen Start mit
  Port-Override. Er ist lokal und unversioniert. Der Quellcommit und die
  GitHub-Prüfergebnisse sind versioniert bzw. remote prüfbar.
  Der Befund deckt den lokalen Entwicklungsfall ab. Plattformübergreifender
  Einsatz, Training, Release, Pilotfreigabe und Projektabnahmen bleiben offen.
- **Historie / History** Der [August-Nachweis](../2026-08-29-home-baseline-absdd-gate-verzahnung/image-impact.json)
  bleibt unverändert. HOSK/GWDG dient als externer Vergleich für den Kontext.
- **CI** [Pin-Contracts und Podman-Prüfung](https://github.com/hindermath/absdd-image-sandbox/actions/runs/46368767419)
  und [CodeQL](https://github.com/hindermath/absdd-image-sandbox/actions/runs/46152222319)
  sind Quell- und Workflow-Belege. Das lokale Image hat keine daraus ableitbare
  Artefaktprovenienz.

*The 4 December untracked ABS-DD session log records a native Linux/ARM64
build in a Podman VM on macOS and a local start with a port override.
The local image ID is shortened. The digest and live recheck remain open.
The commit and GitHub checks can be verified independently. The scope is a
local development case. Cross-platform, training, release, pilot and project
acceptance remain open. The August record remains tied to its historical
configuration. HOSK/GWDG is an external comparison.*

## Einzelbelege / Evidence by check

| Prüfung / Check | Befund / Observation | Offener Pflichtbeleg für den jeweiligen Einsatz / Open evidence for intended use |
|---|---|---|
| `build` | `Partly Fulfilled` · Lokales Sitzungsprotokoll vom 4. Dezember meldet nativen Build mit Profil all. / 4 December local session log records a native build with profile all. | Open – reproduzierbarer Build-Nachweis für den Zielumfang. / Open – reproducible build record for the intended scope. |
| `compose` | `Partly Fulfilled` · Konfiguration geprüft. Dienst laut Sitzungsprotokoll healthy nach lokalem Port-Override und VM-Neustart. / Configuration checked. Session log reports a healthy service after a local port override and VM restart. | Open – Standardkonfiguration und portable Reproduktion ohne lokalen Override. / Open – default configuration and portable reproduction without the local override. |
| `toolchain` | `Partly Fulfilled` · Sitzungsprotokoll meldet erfolgreiche Prüfungen der sechs Toolchains sowie PowerShell und OpenCode. / Session log reports six toolchain checks plus PowerShell and OpenCode. | Open – genauer Versions- und Prüfbericht pro unterstützter Plattform. / Open – versioned test results for each supported platform. |
| `ociDigest` | `Not Assessed` · Image-ID 9faa59f0483e ist eine gekürzte lokale ID. Der Podman-Endpunkt war bei der lesenden Nachprüfung nicht erreichbar. / 9faa59f0483e is a shortened local image ID. The Podman endpoint was unavailable for the read-only recheck. | Open – OCI-Registry-Digest und Zuordnung zum gebauten Image. / Open – OCI registry digest and binding to the built image. |
| `sbom` | `Partly Fulfilled` · CycloneDX-Ausgabe laut Sitzungsprotokoll erzeugt. / The session log records successful CycloneDX generation. | Open – dauerhaft verfügbare, digestgebundene Software-Stückliste und gegebenenfalls VEX. / Open – retained, digest-bound software bill of materials and VEX where applicable. |
| `secrets` | `Not Assessed` · Ältere Nachweise gelten für ihre jeweilige Konfiguration. / Earlier evidence applies to its own configuration. | Open – Umgang mit Zugangsdaten und Abschirmung im vorgesehenen Profil. / Open – credential handling and containment for the intended profile. |
| `mounts` | `Not Assessed` · Der aktuelle Sitzungsbericht weist keine effektiven Mounts oder Schreibgrenzen aus. / The current session note does not show effective mounts or write boundaries. | Open – Einbindungen und Durchsetzung der Schreibgrenzen für den vorgesehenen Einsatz. / Open – mount and write boundary enforcement for the intended use. |
| `network` | `Partly Fulfilled` · OpenCode Web antwortete laut Sitzungsprotokoll lokal auf 127.0.0.1:5199 mit HTTP 200. / The log reports HTTP 200 on local OpenCode Web at 127.0.0.1:5199. | Open – verbindliche Port- und Netzwerkgrenzen, ausgehender Zugriff und Portabilität. / Open – approved ports, network boundaries, egress and portability. |
| `ci` | `Partly Fulfilled` · GitHub meldet erfolgreiche Pin-Contracts auf Linux, Windows und macOS und erfolgreiche Pin-Prüfung mit Podman. / GitHub reports successful Pin Contracts on Linux, Windows and macOS and successful pin validation with Podman. | Open – Build-/Laufzeitprüfung und Provenienz für dasselbe Image im Zielumfang. / Open – build/runtime checks and provenance for that image in the intended scope. |

## Entscheidung und Übergabe / Decision and handoff

Der dokumentarische Quellenabgleich ergibt `NeedsRemediation`. Eine
Übernahme- oder Restrisikoentscheidung liegt nicht vor. Zuständig für
technische Folgebelege ist ABS-DD Feature 004. Plattform- und
Barrierefreiheitsbelege verfolgen [#146 AMD64](https://github.com/hindermath/absdd-image-sandbox/issues/146),
[#147 Windows/WSL2](https://github.com/hindermath/absdd-image-sandbox/issues/147)
und [#148 Barrierefreiheit](https://github.com/hindermath/absdd-image-sandbox/issues/148).
Wiedervorlage vor jeder Übergabe, spätestens 2026-12-31. Die zuständige Rolle
dokumentiert den freigegebenen Einsatz und etwaige akzeptierte Restrisiken.
Die Übergabe an Position 8 bleibt bis dahin `Open`.

*The documentary evidence check records NeedsRemediation. The adoption
decision and any residual-risk acceptance are open. ABS-DD feature 004
and the linked issues own technical follow-up. Reassess before any
handoff, by 31 December 2026 at the latest. The responsible role records
the approved scope and any accepted risks. The handoff to position 8 is open.*
