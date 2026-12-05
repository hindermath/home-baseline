<!-- intake-authoring:begin -->
# Lastenheft: Bestehende ABS-DD-Sandbox als Level-2-Baseline übernehmen

**Dokumenttyp:** Spec-Kit Intake / Lastenheft

**Stand:** 2026-12-05

**Reihenfolge:** sichtbare Position 7

**Status:** Intake für separates Review vorbereitet. Baseline-Freigabe offen.

## Ziel und Geltungsbereich / Goal and scope

Dieses Lastenheft dient ausschließlich der Entscheidung, ob die bestehende
`absdd-image-sandbox` für den belegten Level-2-Einsatz als Referenz gilt.
Es spezifiziert weder einen neuen Container noch eine erneute Härtung. Die
abgeschlossene [Position 5](Lastenheft_Mitgeltende-Dokumente-Spec-Kit-Verzahnung.024-mitgeltende-dokumente-verzahnung.md) dient als
historische Bewertungsgrundlage, nicht als bindende Serienabhängigkeit.
Position 39 ist der einzige eingehende Serienvorgänger; seine Kante ist
beratend. Position 8 benötigt die bestätigte Sandbox Baseline
aus Position 7. Der aktuelle Beleg deckt einen lokalen Entwicklungsfall auf
macOS mit Podman-VM und Linux/ARM64 ab. Die Übernahme als Baseline steht aus.

*Decide only whether to adopt the existing `absdd-image-sandbox` as the
technical reference for the evidenced Level-2 use. This intake does not
specify a new container or repeat hardening work. Completed position 5 is
historical assessment evidence, not a binding series dependency. Position 39
is the only incoming series predecessor, and its edge is advisory. Position 8
needs a confirmed sandbox baseline from
position 7. Current evidence covers local development on macOS with a Podman VM
and Linux/ARM64. Baseline adoption is pending.*

## Nachweisanforderungen / Evidence requirements

- Den [datierten Nachweis](docs/security/secure-development/2026-12-05-absdd-level2-baseline-handoff/evidence-matrix.md)
  mit Quellcommit, Image-Identität, Plattform, Profil und Einsatzgrenze verwenden.
  Die neun Prüfaspekte aus der Nachweismatrix einzeln für den beantragten
  Einsatz bewerten, ohne bestehende Prüfungen neu zu spezifizieren.
  Eine lokale Image-ID ersetzt keinen Registry-Digest. Der Image-Build
  ersetzt keine Projekt-Builds; diese werden in Position 8 getrennt geführt.
  Fehlende Pflichtbelege bleiben `Open`.
- Den [August-Stand](docs/security/secure-development/2026-08-29-home-baseline-absdd-gate-verzahnung/image-impact.json)
  als historischen Nachweis erhalten. Früher erhobene Befunde gelten jeweils für
  die dort gebundene Konfiguration. HOSK/GWDG dient als externer Vergleich.
- Die vier Prüfungen `baseline`, `delta`, `closure` und bei Image-Wirkung
  `image-impact` gemäß [Prüfvertrag](docs/security/secure-development/README.md)
  anwenden. Anwendbarkeit und Umsetzung getrennt bewerten. Für `training`
  und `mixed` gilt die Runbook-Pflicht. Für `development` gilt ein Runbook
  oder eine begründete `N/A`-Entscheidung.
- NIST SSDF und CWE Top 25 bilden die Secure-Development-Basis. SBOM,
  gegebenenfalls VEX und CI-Provenienz nach SLSA betreffen Image und Lieferkette.
  KI dient hier als Entwicklungswerkzeug. AI-SBOM ist für diesen Einsatz
  `N/A`. ASVS, Zero Trust, C3A/C5 und regulatorische Anwendbarkeit für den
  jeweiligen Einsatz begründet bewerten. Container-first vor dem ersten
  Agentenaufruf sowie Tastatur- und textorientierte Nutzung prüfen.

*Use the dated record with the source commit, image identity, platform, profile
and scope. Assess build, Compose, toolchain, OCI digest, SBOM, secrets, mounts,
network and CI individually without specifying existing checks again.
A local image ID does not replace a registry digest. Track product builds
separately in position 8; an image build does not prove them. Keep missing
evidence Open. Preserve the August record for its
original configuration. HOSK/GWDG is an external comparison. Apply the four
checks, applicability and implementation axes, and runbook rules from the
shared contract. Carry forward security applicability, container-first and
accessibility checks for the intended use.*

## Übergabe und Abnahme / Handoff and acceptance

1. Position 7 dokumentiert den erlaubten Einsatzbereich, die exakte
   Nachweisbindung, offene Pflichtbelege sowie Parteien und Fristen für
   verbleibende Punkte. Technische Arbeiten gehören zu
   [ABS-DD Feature 004](https://github.com/hindermath/absdd-image-sandbox/tree/69d367bb4499e2e491107815837dd6cbf1421279/specs/004-container-hardening-followup)
   und den dortigen Issues. Es gibt hier keinen Auftrag für einen neuen
   Container, Änderungen an der Sandbox oder einen Rollout.
2. Die zuständige Rolle entscheidet gesondert über die Übernahme und
   gegebenenfalls akzeptierte Restrisiken. Technische Validierung,
   Pilotfreigabe, Projektabnahme und allgemeine Sandbox-/Flottenfreigabe
   haben jeweils eigene Nachweise und Entscheidungsgrenzen.
3. Position 8 erhält erst dann eine bestätigte Übergabe, wenn die
   Pflichtbelege für ihren vorgesehenen Einsatz vorliegen und die
   Entscheidung für diesen Umfang dokumentiert ist. Bis dahin bleibt
   Position 8 `Blocked`.

*Position 7 records the approved scope, source bindings, remaining mandatory
evidence and owners. Technical follow-up stays with ABS-DD feature 004 and its
issues. The responsible role records the adoption decision and any accepted
residual risks separately. Position 8 stays Blocked until its intended use
has the required evidence and a confirmed handoff.*

<!-- intake-authoring:prompts -->
## Copy-Ready Spec Kit Prompts

<!-- spec-kit-command-id: speckit.specify -->
### Specify

```text
$speckit-specify Nutze Lastenheft_Secure-Development-Container-Hardening.md als verbindliche Eingabe für Position 7. Verwende den abgeschlossenen Nachweis aus Position 5 als historische Bewertungsgrundlage, nicht als Serien-Gate. Position 39 ist nur beratend verknüpft. Spezifiziere nur die begrenzte Bestätigung und Übergabe der bestehenden ABS-DD-Sandbox für den belegten Einsatz. Wiederhole keine bereits spezifizierte technische Härtung. Binde den datierten Nachweis an Quellcommit, Image-Identität, Plattform und Einsatzbereich. Führe die neun Prüfaspekte einzeln, fehlende Belege als Open und technische Restarbeit unter ABS-DD 004 und bestehenden Issues. Definiere die gesondert zu bestätigende Übergabe an Position 8. Sandbox-Änderung, Rollout und Freigabe bleiben außerhalb dieses Auftrags.
```

<!-- spec-kit-command-id: speckit.autonomous -->
### Autonomous

```text
$speckit-autonomous Lastenheft_Secure-Development-Container-Hardening.md deliveryAuthority=LocalImplementation. Nur auf separaten Auftrag nach bestandenem Intake Review ausführen. Begrenze die lokale Umsetzung auf die dokumentarische Übernahme mit Nachweisgrenzen und die Vorbereitung der getrennten Entscheidung durch die zuständige Rolle. Keine Änderung der Sandbox, keine Git-Lieferung, kein Folgefeature und keine Freigabe vorwegnehmen.
```

<!-- intake-authoring:end -->
