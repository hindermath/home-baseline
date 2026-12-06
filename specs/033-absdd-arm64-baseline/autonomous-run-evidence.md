# Laufnachweis für Feature 033 / Run evidence for feature 033

Start am 6. Dezember 2026 auf `75ca6733c5276e0a2a454cef8bcd8cb2161de34e`
mit `LocalImplementation`. Der [akzeptierte Intake Review](../secure-development-container-hardening-intake-review/intake-review-result.json)
und das [Serienmanifest](../../requirements/intakes/series/home-baseline-delivery/manifest.json)
sind mit dem Lastenheft im [Laufstatus](autonomous-run-state.json) hashgebunden.
Der Auftrag umfasst die dokumentarische Bewertung und einen Entscheidungsentwurf
für den lokalen ARM64-Einsatz. Der Lauf erteilt keine Übernahme, Freigabe
oder Lieferung.

*The local run binds the reviewed intake and series to the start revision.
It assesses the local ARM64 candidate and prepares a decision draft.
Adoption, approval and remote delivery are separate.*

## Vor der Umsetzung / Before implementation

- Bash prüfte den Source-Stand, den aktuellen Einzelreview und den Vorgängerlauf.
  Das Start-Arbeitsverzeichnis war sauber. Der lokale Branch und die
  Feature-Metadaten wurden mit dem Spec-Kit-Feature-Vertrag gebunden.
- Der Modell-Preflight bestätigte den Zugriff. Der Phasenrunner validierte
  die eindeutigen Codex-Profile und verwendet für diesen Lauf zusätzlich ein
  unabhängiges, lesendes Postflight-Programm. Die vorhandene Profilbindung
  blieb erhalten. Zustandsübergänge und Phasenergebnisse sind separat in der
  Laufdatei gebunden.
- Die lesende Podman-Abfrage am 6. Dezember bestätigte den gebundenen
  Linux/ARM64-Container als laufend und `healthy`. Ein lokaler GET auf
  `http://127.0.0.1:5199/` ergab HTTP 200. Die Daten stammen aus
  `podman container inspect`, `podman image inspect` und dem lokalen HTTP-Aufruf.
  Die Abfragen haben keine Sandbox-Konfiguration geändert. Die Beobachtung
  deckt keine Plattformfreigabe und keinen Nachweis der Durchsetzung von
  Schreib- oder Netzwerkgrenzen ab.

*Bash verified the source state, accepted review and previous feature status.
The configured model passed its preflight. An independent, read-only gate
checks each routed result. Read-only inspection verified the selected
container was running and healthy on Linux/ARM64, and the loopback HTTP
request returned 200. These observations cover the local case only.*

## Verteilung und Nachweisgrenze / Distribution and evidence boundary

Remote-Lieferung, Merge, Home-Sync, Tests an Projekt-Repos und Änderungen an
Image, Container oder Betrieb sind für diesen Lauf außerhalb des Auftrags.
Die lesend beobachtete Image-ID und der lokale OCI-Manifest-Digest belegen
die Identität. Die Zuordnung zum ABS-DD-Quellcommit und die technische
Abnahme bleiben gesonderte Belege. Ein positives Prüfergebnis zum Laufzustand
ist keine Baseline-Entscheidung.

*Remote delivery, home sync, project tests and changes to the runtime are
out of scope. The identifiers prove the local image's identity. Source
provenance and technical acceptance are separate evidence.*

Lokale Laufzeitbeobachtung / Local runtime observation: `specs/033-absdd-arm64-baseline/evidence/runtime-observation.json`. SHA-256 `99f15115a80db05f23579d74e58d50d73a9c66532b1a324bbb5744087e639c75`.
