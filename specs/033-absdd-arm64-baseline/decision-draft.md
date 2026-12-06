# Entscheidungsentwurf / Decision draft

**Entwurfsdatum / Draft date: 2026-12-06. Unsigniert / Unsigned.**
**Tatsächlicher Status: Übergabe gesperrt / Actual status: Handoff blocked.**
Übernahme `Open`; Position 8 `Blocked`. Keine technische Schließung oder menschliche Freigabe ist dokumentiert. / Adoption is Open; position 8 is Blocked. No technical closure or human approval is recorded.

## Gebundene Grundlage / Bound basis

[Baseline-Bewertung vom 2026-12-06](baseline-assessment.md), vollständiger normalisierter SHA-256:
`a0eabd3e40783f8e2eee3a89ff75e31ddc71a1fc8f3462e097be910d4065ec70`.
Strikt UTF-8 lesen, ein führendes BOM entfernen, CRLF/CR zu LF normalisieren, danach SHA-256 bilden. Der Hash bindet den Dokumentstand, keine Zustimmung. / Decode strict UTF-8, remove one leading BOM and normalize newlines before hashing. The hash identifies the reviewed document, without granting consent.

Einsatz S: lokaler Entwicklungsfall auf ARM64-macOS, Podman-VM, `linux/arm64`, Profil `all`, lokale Oberfläche und begrenzte freigegebene Arbeitsverzeichnisse. Kandidat K: [ABS-DD](https://github.com/hindermath/absdd-image-sandbox), Commit `69d367bb4499e2e491107815837dd6cbf1421279`, Image `localhost/absdd-image-sandbox_ade:latest`, Image-ID `sha256:9faa59f0483ecc7033a3c5d0748b9f6024a171b0222ccff5be2a9f4691fa8944`, Manifest-Digest `sha256:4518fc1dd071c7fbcaada5741ce1118577a8bf958c244ab421ea027e4a0e0200`. Quellbindung Open. / Only the pinned K/S local development case is assessed; image-to-source linkage remains Open.

Grundlagen sind H vom 2026-12-05 und die bereitgestellte Beobachtung O vom 2026-12-06, wie in der Bewertung verlinkt. O meldet healthy/HTTP 200 auf Loopback, 13 RW/1 RO, schreibbares Root-Dateisystem und no-new-privileges; dies schließt weder Herkunft noch wirksame Grenzen. / The assessment links dated H and O. Reported health, reachability and settings do not close provenance or enforcement gaps.

## Sperrgründe und Verantwortliche / Hold reasons and owners

Alle neun Pflichtaspekte bleiben Open: exakter reproduzierbarer Build mit Basis-Pins; versionierte Compose-Konfiguration und lokaler Override samt Reproduktion; Toolversionen mit Linux/ARM64-Funktionsprüfung; Revision–Build–Digest-Bindung; dauerhafte digestgebundene SBOM und relevante CVE-/bedingte VEX-Bewertung; praktischer Credential-/Logschutz; freigegebene Mount-Liste mit erlaubten/abgewiesenen Schreibzugriffen; lokale Ports und Egress-Durchsetzung; zurechenbare Herkunft desselben Images. Registry-Digest allein N/A für unverteilte lokale Nutzung. / All nine mandatory aspects remain Open, covering exact build, configuration, tools, source binding, component inventory, credential/log protection, mounts, network limits and attributable provenance. Only registry digest is N/A while undistributed.

Restrisiken: unbekannte Build-/Komponenteninhalte, Konfigurationsdrift, unbewiesene Werkzeugfunktion, Credential-Abfluss, Änderung von Hostdateien und unbekannter ausgehender Zugriff. ABS-DD-Sicherheits-/Architekturbelege und Runbook sind noch bereitzustellen; regulatorische Kontexte und praktische A11Y-/Produktabnahmen bleiben Open. Anwendbarkeit eines Standards bedeutet keinen Standardpass. / Risks include uncertain inputs, drift, tool behavior, credential exposure, host-file modification and outbound access. Security documents, runbook, regulatory context and practical acceptance remain separate gaps; applicability does not establish compliance.

Technischer Evidence-Owner: ABS-DD Feature 004 und seine Issues. Dokument-Owner/Reviewer: Home Baseline Position 7. Zuständige menschliche Home-Baseline-Rolle entscheidet über Übernahme und begründete Restrisiken. **Personenzuordnung, benannter Reviewer, Entscheidungsdatum und Signatur: Open.** Security-Owner klärt die offenen Rechts-/Datenkontexte. / Technical proof belongs to ABS-DD feature 004; position 7 assembles and reviews it. The authorized human Home Baseline role owns adoption and risk decisions. Named people, decision date and signature remain Open; the Security owner resolves legal/data context.

## Prüffähige Entscheidungsregel / Verifiable decision rule

Der aktuelle Fall ist die erste Zeile. Alle drei Zeilen sind Dokumentprüfungen, keine ausgeführte Abnahme. / The current case is row one. All rows describe documentary checks, not actual acceptance.

| Fall / Case | Pflichtbelege für K/S / Mandatory evidence | Menschliche Entscheidung / Human decision | Ergebnis / Outcome |
|---|---|---|---|
| Pflichtlücke, aktuell / Any mandatory gap, current case | Mindestens eine Lücke, hier neun / at least one gap, nine here | Open; auch Risikozustimmung ersetzt keinen Beleg / risk acceptance cannot substitute | Übergabe gesperrt; Position 8 Blocked / handoff blocked |
| Vollständig ohne Entscheidung, hypothetisch / Complete, no decision | Alle anwendbaren Belege vorhanden, geprüft, zurechenbar / all applicable proof present and reviewed | Fehlt / absent | Übergabe gesperrt; Position 8 Blocked / handoff blocked |
| Vollständig mit Entscheidung, hypothetisch / Complete with decision | Alle anwendbaren Belege für denselben K/S vorhanden / complete for the same K/S | Zuständige Rolle mit Name, Datum, Einsatz, Bewertungshash, Restrisiken und Wiedervorlage dokumentiert / authorized, attributable and scoped record | Übergabe bestätigt wäre möglich; Position 8 braucht eigene Prüfungen und Autorität / confirmation could be recorded; project checks and authority remain separate |

Änderungskriterien: (1) Jede offene Pflichtzeile erhält verlinkten, datierten, kandidaten-/einsatzgebundenen Nachweis, benannten Owner/Reviewer und geprüftes Ergebnis; Pflichtlücken dürfen nicht als Restrisiko umbenannt werden. (2) INPUT/SERIES/STATE/EVIDENCE/DOCS werden mit tatsächlichen Befehlen, macOS-Plattform, Scope, Exitcodes und aktuellen Hashes belegt. (3) Erst danach entscheidet die zuständige menschliche Rolle ausdrücklich für K/S; bei geändertem Bewertungsstand neu hashen und prüfen. / To change the decision, close every applicable evidence gap with attributable reviewed proof, record actual coordinator gates and hashes, then obtain the authorized human decision for this exact use. Evidence changes require a fresh hash and review.

Wiedervorlage vor jeder Übergabe, spätestens **2026-12-31**, bei Kandidaten-/Einsatz-/Belegänderung; Verteilung aktiviert Registry-/Release-Prüfungen. Nächste Aktion: ABS-DD-Owner liefert die neun Belegpakete und den Sicherheitsindex; Position 7 prüft, menschliche Rolle entscheidet später. / Reassess before handoff, by the deadline and on change; distribution triggers registry/release review. Next, ABS-DD supplies proof and the security index, position 7 reviews, and the human role decides later.

Position 5 bleibt historisch; Position 39 alleiniger beratender Vorgänger; Position 8 Blocked mit eigenen späteren Projektprüfungen. AMD64, Windows/WSL2, Schulung, Release, Rollout und neue Kandidaten sind keine übertragbaren Nachweise. Dieser Entwurf ersetzt oder löscht keine frühere Evidence. / Preserve ordering and historical records. Other platforms, teaching, releases, rollout and changed candidates require separate evidence and authority.

Text zuerst, DE/EN gleichwertig; vollständige Bedingungen machen ein Diagramm entbehrlich. Praktische Tastatur-/Screenreader-/Braille-/Rendererprüfung bleibt Open. [Prüfnotizen](verification-notes.md) dokumentieren ausschließlich tatsächlich ausgeführte Dateiprüfungen. / Equivalent text states every condition; no diagram is needed. Practical accessibility remains Open; verification notes cover actual file checks only.
