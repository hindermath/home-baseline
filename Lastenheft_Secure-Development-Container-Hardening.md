<!-- intake-authoring:begin -->
# Lastenheft: ABS-DD-Sandbox als Referenz für lokale ARM64-Entwicklung bewerten

**Dokumenttyp / Document type** Spec-Kit Intake / Lastenheft

**Stand / Date** 2026-12-06

**Reihenfolge:** sichtbare Position 7

**Status / Status** Zur Prüfung des Lastenhefts vorbereitet. Übernahmeentscheidung und Übergabe offen. / Prepared for intake review. Adoption decision and handoff pending.

## Zielgruppe und Begriffe / Audience and terms

Dieses Lastenheft richtet sich an die Verantwortlichen für Home Baseline und
ABS-DD sowie an technische Prüfer*innen. Grundkenntnisse zu Git-Commits,
Containern und Dateirechten genügen. Spec-Kit-Erfahrung wird nicht vorausgesetzt.
Für Lernende beschreibt der Text die Entscheidung und ihre Grenzen. Ein
Schulungs- oder Inbetriebnahmeleitfaden ist ein eigener Auftrag.

Ein **Intake Review** prüft das Lastenheft vor einem Spec-Kit-Lauf. Die
**Baseline** ist die ausdrücklich bestätigte technische Referenz für einen
bestimmten Einsatz. Ein **OCI-Manifest-Digest** ist die Prüfsumme der Beschreibung
eines Container-Images. Er identifiziert dieses Manifest. Die **Übergabe**
verknüpft die Entscheidung und die Belege mit Position 8.

*This intake is for Home Baseline and ABS-DD maintainers and technical
reviewers. Basic knowledge of Git commits, containers and file permissions
is enough. No prior Spec Kit experience is required. Learners can read it
to understand the decision and its limits. Training and setup instructions
are separate work. An intake review checks the requirements before a run.
The baseline is the explicitly approved technical reference for a specific
use. An OCI manifest digest is the checksum that identifies the image
manifest. The handoff links the decision and evidence to position 8.*

## Einsatz und Referenzkandidat / Use and reference candidate

Bewertet wird ausschließlich **lokale Entwicklung auf einem ARM64-Mac mit
einer Podman-VM, einem Linux/ARM64-Container und Profil `all`**. Gemeint ist
der einzelne beobachtete Entwicklungsfall mit lokal erreichbarer Oberfläche
und einem begrenzten Satz freigegebener Arbeitsverzeichnisse. AMD64,
Windows/WSL2, Schulungsbetrieb, Release, Verteilung, Flottenrollout und
Projektabnahmen liegen außerhalb dieses Auftrags. Die Bewertung baut und
ändert kein Sandbox-Image und startet keinen Dienst.

| Bindung / Binding | Wert / Value |
|---|---|
| ABS-DD-Quellkandidat / Source candidate | [`69d367bb4499e2e491107815837dd6cbf1421279`](https://github.com/hindermath/absdd-image-sandbox/commit/69d367bb4499e2e491107815837dd6cbf1421279) |
| Lokale Image-ID / Local image ID | `sha256:9faa59f0483ecc7033a3c5d0748b9f6024a171b0222ccff5be2a9f4691fa8944` |
| Lokaler OCI-Manifest-Digest / Local OCI manifest digest | `sha256:4518fc1dd071c7fbcaada5741ce1118577a8bf958c244ab421ea027e4a0e0200` |

Das [historische Build- und Laufprotokoll](docs/security/secure-development/2026-12-05-absdd-level2-baseline-handoff/evidence-matrix.md)
ordnet das Image dem Quellkandidaten zu. Die Podman-Inspektion vom
6. Dezember hat Identität und gespeicherte Konfiguration bestätigt. Sie hat
den Quellcommit und die Durchsetzung der Einstellungen im Betrieb nicht
bestätigt. Der Zuordnungsnachweis bleibt offen. Der neuere ABS-DD-Stand
`159de81` enthält geänderte .NET-Basisimage-Pins. Ein Wechsel des Kandidaten,
Profils oder Einsatzes erfordert eine neue Bewertung.

*Assess only local development on an ARM64 Mac with a Podman VM, the Linux/ARM64
container and profile `all`. This is a single local development case with a
locally accessible interface and an approved set of work directories. The table
pins the candidate. The earlier session associates the build with that source.
The 6 December inspection confirms the stored image and configuration. Strong
source binding and runtime enforcement remain open. The newer ABS-DD commit
changes .NET base images. A change to the candidate, profile or scope requires
new assessment. Other platforms, teaching, distribution, release, rollout
and project acceptance are out of scope. The assessment changes no container
image and starts no service.*

## Pflichtbelege für diesen Einsatz / Mandatory evidence for this use

Die technische Zuständigkeit liegt bei ABS-DD Feature 004 und den zugeordneten
Issues. Position 7 erfasst Nachweis, Status und offene Punkte zu jeder Zeile.
Jeder offene Pflichtbeleg hält die Übergabe gesperrt. Ein `N/A` braucht eine
Begründung für genau diesen Einsatz. Projekt-Builds werden getrennt unter
Position 8 betrachtet. Der [August-Nachweis](docs/security/secure-development/2026-08-29-home-baseline-absdd-gate-verzahnung/image-impact.json)
bleibt historisch. HOSK/GWDG dient als externer Vergleich.

| Prüfaspekt / Check | Mindestbeleg und Konsequenz / Minimum evidence and consequence |
|---|---|
| Build | Reproduzierbares Buildprotokoll mit Quellcommit, Basisimage-Pins und Profil `all`. Fehlende Reproduzierbarkeit bleibt `Open`. / Reproducible build record for the exact source, base images and profile. Missing reproduction stays open. |
| Compose | Versionierte Dienstkonfiguration mit nachvollziehbarem lokalem Port-Override oder gleichwertiger Konfiguration. Fehlende Reproduktion bleibt `Open`. / Versioned service configuration with a documented local port override or equivalent. Missing reproduction stays open. |
| Toolchain | Versionsliste und erfolgreiche kurze Funktionsprüfungen der im Profil genutzten Werkzeuge auf Linux/ARM64. Fehlende Ergebnisse bleiben `Open`. / Version list and passing smoke checks for the tools used in the profile on Linux/ARM64. Missing results stay open. |
| OCI-Digest | Nachvollziehbare Zuordnung des lokalen Manifest-Digests zum Quellcommit und zum Build. Fehlende Zuordnung bleibt `Open`. Registry-Digest `N/A`, da rein lokal und ohne Verteilung. / Bind the local manifest digest to source and build. Missing binding stays open. Registry digest is N/A for undistributed local use. |
| SBOM | Dauerhaft verfügbare, digestgebundene Software-Stückliste. VEX dokumentiert die Auswirkung relevanter bekannter Schwachstellen, falls vorhanden. Fehlende Pflichtbelege bleiben `Open`. / Retained, digest-bound software bill of materials, with VEX for relevant known vulnerabilities. Missing required evidence stays open. |
| Secrets | Praktischer Nachweis für begrenzten Zugriff auf Zugangsdaten und dafür, dass Prüfprotokolle keine Geheimniswerte enthalten. Fehlende Prüfung bleibt `Open`. / Verify limited credential access and secret-free test logs. Missing verification stays open. |
| Mounts | Freigegebene Liste eingebundener Pfade mit Leserechten und Schreibrechten. Im Betrieb die erlaubten und abgewiesenen Schreibzugriffe nachweisen. Fehlender Einsatz- oder Durchsetzungsnachweis bleibt `Open`. / Approved list of mounted paths and permissions, with runtime evidence for allowed and denied writes. Missing scope or enforcement proof stays open. |
| Netzwerk | Zugelassene lokale Ports und erlaubte ausgehende Verbindungen dokumentieren. Lokalen Zugriff und Netzwerkgrenzen praktisch nachweisen. Fehlende Prüfung bleibt `Open`. / Document local ports and allowed egress. Verify local reachability and network boundaries. Missing verification stays open. |
| CI und Herkunft | Für dasselbe Image nachvollziehbare Build-Herkunft mit Quelle, Build-Konfiguration und Artefaktbindung. Für diesen lokalen Fall kann ein gleichwertiger lokaler Beleg die CI ersetzen. Fehlende Herkunft bleibt `Open`. / Attribute the same image to its source and build configuration. Equivalent local evidence may substitute for CI for this local use. Missing provenance stays open. |

Die Prüfungen `baseline`, `delta`, `closure` und bei Image-Wirkung
`image-impact` folgen dem [Prüfvertrag](docs/security/secure-development/README.md).
Anwendbarkeit und Umsetzung werden getrennt ausgewiesen. Für `development`
gilt ein Runbook, also eine Betriebsanleitung, oder ein begründetes `N/A`.
NIST SSDF und CWE Top 25 bilden die Secure-Development-Basis. SBOM,
gegebenenfalls VEX und Herkunft nach SLSA betreffen die Lieferkette. KI ist
ein Entwicklungswerkzeug. AI-SBOM ist damit für diesen Einsatz `N/A`. ASVS,
Zero Trust, C3A/C5 und regulatorische Anwendbarkeit werden für den konkreten
Umfang begründet. Agentenarbeit beginnt erst in der freigegebenen Sandbox.
Zugänglichkeit der Entscheidungsdokumentation wird textorientiert geprüft.
Eine praktische Plattform- oder Barrierefreiheitsabnahme folgt eigenen Aufträgen.

*ABS-DD feature 004 owns technical follow-up. Position 7 records evidence and
state for every row. Any open mandatory item holds the handoff. Project builds
are separate in position 8. The earlier August record remains historical.
Use the shared security checks and record applicability separately from
implementation. Development requires an operations guide or reasoned N/A.
Apply the stated security and supply-chain standards. AI is development
tooling and AI-SBOM is N/A in this scope. Check accessible presentation of the
decision record. Practical accessibility and platform acceptance remain
separately governed.*

## Entscheidung, Abnahme und Übergabe / Decision, acceptance and handoff

1. Position 7 legt einen datierten Entscheidungsvermerk mit Kandidat,
   Einsatzbereich, Status und Belegverweis je Zeile, verantwortlicher Rolle
   und Wiedervorlage an. Die dokumentarische Abnahme kann auch mit dem
   Ergebnis **Übergabe gesperrt** erfolgen. Dafür muss der Vermerk jeden
   offenen Pflichtbeleg und seine nächste zuständige Stelle nennen.
2. **Übergabe bestätigt** setzt voraus, dass alle anwendbaren Pflichtbelege
   für denselben Kandidaten vorliegen und die zuständige Home-Baseline-Rolle
   die Übernahme für diesen Einsatz ausdrücklich dokumentiert. Die zuständige
   Person hält etwaige akzeptierte Restrisiken mit Begründung und
   Wiedervorlage fest. Ein offener Pflichtbeleg oder eine fehlende
   Entscheidung bedeutet **Übergabe gesperrt**.
3. Position 8 bleibt bis zur bestätigten Übergabe für ihren vorgesehenen
   Einsatz `Blocked`. Ihre Projektprüfungen und Freigaben bleiben getrennt.
   Position 5 ist historischer Bewertungskontext. Position 39 ist der einzige
   eingehende Serienvorgänger und nur beratend.

*Produce a dated decision record with candidate, scope, status and evidence
for each row, owners and reassessment triggers. A documented hold is a valid
outcome of position 7 and lists every unresolved mandatory item. A confirmed
handoff requires every applicable mandatory item for the same candidate and
the authorized Home Baseline role's recorded decision. Any accepted residual
risk requires human approval and justification. Position 8 remains Blocked
until the handoff covers its intended use. Position 5 is historical, and
position 39 is advisory.*

<!-- intake-authoring:prompts -->
## Copy-Ready Spec Kit Prompts

<!-- spec-kit-command-id: speckit.specify -->
### Specify

```text
$speckit-specify Nutze Lastenheft_Secure-Development-Container-Hardening.md als verbindliche Eingabe für Position 7. Spezifiziere ausschließlich die dokumentarische Bewertung des fest gebundenen ABS-DD-Kandidaten für lokale Linux/ARM64-Entwicklung auf einem ARM64-Mac mit Podman-VM und Profil all. Übernimm die Pflichtbelege, Zuständigkeiten und Grenzen. Der Entscheidungsvermerk kann mit gesperrter Übergabe abgenommen werden. Eine bestätigte Übergabe setzt sämtliche anwendbaren Pflichtbelege und die dokumentierte Übernahmeentscheidung für denselben Einsatz voraus. Position 8 bleibt bis dahin Blocked. Behandle Position 5 als historisch und Position 39 als beratend. Keine technische Sandbox-Änderung, kein Rollout und keine Freigabe.
```

<!-- spec-kit-command-id: speckit.autonomous -->
### Autonomous

```text
$speckit-autonomous Lastenheft_Secure-Development-Container-Hardening.md deliveryAuthority=LocalImplementation. Nur auf separaten Auftrag nach bestandenem Intake Review ausführen. Begrenze die lokale Umsetzung auf die dokumentarische Bewertung des gebundenen Kandidaten für die lokale ARM64-Entwicklung. Dokumentiere die Entscheidung oder die gesperrte Übergabe mit ihren offenen Pflichtbelegen. Keine Sandbox-Änderung, Git-Lieferung, Freigabe, kein Rollout und kein Folgefeature.
```

<!-- intake-authoring:end -->
