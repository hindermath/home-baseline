# Leere Berichtsvorlage: Preset-Praxistest / Blank report: preset end-to-end test

Diese Vorlage bleibt leer, bis ein Maintainer einen konkreten Lauf beauftragt. Der ausgefüllte Bericht wird **außerhalb des Test-HOME** gespeichert. Vor öffentlicher Veröffentlichung werden Personen-, Geräte- und lokale Pfadangaben sowie Logs geprüft und bereinigt. Vor den Restarbeiten auf die [persönliche Abnahme](acceptance.md) warten. Aufbewahrung gesondert festlegen.

Keep this template blank until a maintainer requests an exact run. Save the completed report **outside the test HOME**. Before public release, review and remove personal, device and local-path details and unsafe log content. Wait for [personal acceptance](acceptance.md#english) before closeout. Agree on retention separately.

## Deutsch: Auftrag und Quellenstand

| Feld | Eintrag |
|---|---|
| Run-ID, Szenario, Start und Abschluss | _auszufüllen_ |
| Maintainer und Startfreigabe | _auszufüllen_ |
| Host oder Sandbox; OS, Architektur, Image falls benutzt | _auszufüllen_ |
| Level-0-Commit und 15-Preset-Matrix-Hash | _auszufüllen_ |
| Modell-/Runner-Profil und Vorprüfung | _auszufüllen_ |
| Shell, Version und tatsächliche Aufrufe | _auszufüllen; [Beispiele](shell-examples.md) sind kein Ausführungsnachweis_ |
| Laufzeitgrenze, Abbruchregel, tatsächliche Dauer | _auszufüllen_ |
| Isoliertes Test-HOME und Hash der echten Home-Dateien vorher/nachher | _nur geschützte Fassung: Pfad; öffentlich: abstrakter Nachweis_ |
| DeliveryMode und Remote-Prüfung | `LocalImplementation`; _keine Remotes belegen_ |
| Verwendete synthetische Testdaten | _auszufüllen_ |

## Deutsch: Level-1/2-Aufbau

| Ebene | Sprache | Commit oder Stand | 15 Presets: Versionen und Hashes | Ergebnis |
|---|---|---|---|---|
| Level 1 – genau ein Repo | Koordination | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ |
| Level 2 – eine Zeile je Sprache | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ |

## Deutsch: Features und Tests

Für **jede Sprache** und jede Position (A/B 1–5, C/D 1–4) eine eigene Zeile anlegen. Bei uncommittierter Arbeit Basiscommit und Hash-Inventar des geprüften lokalen Stands angeben. Befehle, aktuelle Zahlen, Fehler und Skips stammen aus diesem Lauf. Frühere Tests ausdrücklich als historisch markieren, statt sie mitzuzählen. Runner-Selbsttests, Produktfälle und unabhängige Abnahme getrennt ausweisen.

| Sprache | Position und Lastenheft | Commit oder geprüfter lokaler Stand | Testbefehl und Anzahl | Bestanden / Fehlgeschlagen / Blockiert | Wichtiger Belegauszug und Hash |
|---|---|---|---|---|---|
| _auszufüllen_ | 1 – Anwendung | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ |
| _auszufüllen_ | 2 – Tests | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ |
| _auszufüllen_ | 3 – A/B Dialog, C/D Weboberfläche | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ |
| _auszufüllen_ | 4 – A/B TUI, C/D Handbuch | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ |
| _auszufüllen_ | 5 – Handbuch (nur A/B) | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ |

## Laufstatistik / Feature run counts

Einmal pro Gesamtbericht ausfüllen. Je Feature den Beleg mit SHA-256 oben
angeben. Bei Kampagnen dort auch das Worker-Ergebnis mit `Kampagne/Worker`
nennen. Nach Prüfung die folgende Zeile durch den [Prüfvermerk](../../spec-kit-runs/README.md#field-runs)
ersetzen und eine Zeile je gestartetem Feature eintragen. Platzhalter entfernen.

Complete once per report. Cite the feature proof and its SHA-256 above. For
campaigns also identify the worker result as `campaign/worker` there. After
review replace the next marker with the [review record](../../spec-kit-runs/README.md#field-runs)
and enter one row per started feature. Remove placeholders.

FIELD-REVIEW pending

| Typ / Type | Lauf / Run | Serie / Series | Feature | Stand / Stage | Modus / Mode | Kampagne/Worker oder / or - | SHA-256 |
|---|---|---|---|---|---|---|---|
| FIELD | _run_ | _series_ | _feature_ | _stage_ | _mode_ | - | _hash_ |

## Deutsch: Preset-Abdeckung

Die vollständige [Abdeckungsmatrix](preset-coverage-template.md#preset-evidence-fields)
mit Laufkontext und allen 15 Zeilen je Level-2-Sprachpfad hier einfügen.
Gemeinsame Level-1-Kampagnenbelege einmal aufnehmen und je betroffenem
Sprachpfad über ihre Beleg-ID referenzieren. Versions- und Funktionsnachweise
im Bericht zusammenfassen oder dauerhaft erreichbar referenzieren, damit sie
nach der Bereinigung des Test-HOME verständlich bleiben. Getrennte Nachweise
für Negativ-Gates ergänzen und offene oder blockierte Zeilen ausweisen.
Status und belegte Versionsbeziehung für Katalogeinreichungen aus dem
[Runbook](README.md#community-submission-evidence) ableiten.

## Deutsch: Menschliche Prüfung und A11Y

| Prüfpunkt | Tatsächliche Beobachtung, Hilfsmittel und Grenze |
|---|---|
| Persönliche Lernprüfung: Status, Rolle, selbst geprüfte Schritte und Abweichungen | _ausstehend oder mit Beobachtung und Beleg ausgefüllt_ |
| A/B je Sprache, Feature 4 | _Framework und Version, Terminal, Fenstergrößen, Fokus, Korrektur, Wiederherstellung_ |
| CLI/Dialog/TUI oder HTTP/Web: Tastatur, Text und Fehler | _auszufüllen_ |
| Screenreader, Braille und ggf. Textbrowser | _jeweils getrennt ausfüllen oder begründet nicht geprüft_ |
| Start aus dem übergebenen Paket, beide Sprachen | _PDF-Prüfsumme, pwsh zuerst, je Shell Version, Start- und Zielordner, Dateiprüfung, Soll und Ist, Beenden_ |
| [WebCalc C3](scenario-c-webcalc.md) | _Gestaltung, schmale Ansicht, Fokus und Ansagen. Falls WAVE genutzt wurde, Browser, Versionen, Fehler, Kontrastfehler, Warnungen und AIM Score je geprüftem Zustand (Start, Ergebnis, Fehler, Korrektur) angeben._ |
| Web-API (C/D) aus dem PDF | _pwsh und Bash mit curl, lokale Portwahl, Erfolg, Fehler und Korrektur mit HTTP-Status und Inhalt je Sprache_ |
| PDF: Quelle, Hash, Struktur, Sprache, Reihenfolge, Links, Textalternativen | _automatische Strukturprüfung, Sichtprüfung und praktische Tastaturprüfung getrennt zur selben PDF-Fassung_ |
| Nicht geprüfte WCAG-2.2-AA-Kriterien und Grund | _auszufüllen_ |

## Deutsch: Verbesserungen für den nächsten Lauf

Gib je Beobachtung das [Ziel der Verbesserung](README.md#aus-dem-lauf-lernen) an. Nenne das zuständige Preset für projektübergreifende Regeln und den Runbook-Abschnitt oder die Vorlage für feldtestspezifische Details.

Übernimm beim Szenarioabschluss die [Rückblicke aller Sprachpfade](README.md#aus-dem-lauf-lernen), fasse doppelte Beobachtungen zusammen und behalte blockierte Pflichtnachweise im Ergebnis sichtbar. Frühere Logpfade sind optional; der gekürzte, bereinigte Belegauszug muss ohne Test-HOME verständlich sein. Eine Zeile pro relevanter Beobachtung, sonst „keine neue Beobachtung“. Persönliche Rückmeldungen als solche kennzeichnen; ausstehende Prüfung nicht als Ergebnis ausgeben.

| ID, Feature, Sprache | Problem und Belegauszug, Quellpfad/Hash soweit vorhanden | Übertragbare Regel und nicht übertragbares Detail | Szenario/Plattform und Entscheidung | Verantwortlich, Auslöser und nächste Gegenprobe |
|---|---|---|---|---|
| _auszufüllen_ | _auszufüllen_ | _auszufüllen_ | _z. B. Promote oder ObserveAgain_ | _auszufüllen_ |

**Für den nächsten Auftrag:** _nur belegte Regel-IDs und ihren Geltungsbereich oder keine Übernahme_. Effizienz erst nach zwei unabhängigen Feldbeobachtungen bewerten. Git-Zeit oder Git-Volumen ist keine gemessene Arbeitszeit. Keine Freigabe für einen neuen Lauf oder eine Änderung zentraler Regeln.

## Deutsch: Bewertung und Bereinigung

**Nachgewiesen:** _auszufüllen_

**Fehlgeschlagen, blockiert oder nicht anwendbar:** _auszufüllen und begründen_

**Vergleich mit anderem Ausführungsort:** _separate Run-ID und Unterschiede angeben oder N/A_

**Nächste vorgeschlagene Aktion:** _auszufüllen; keine automatische Autorisierung_

**Persönliche Abnahme vor Restarbeiten** · _Ausstehend / Änderungen gewünscht / abgenommen. Person, Datum, Szenarien, Sprachen, Fassung, Prüfsummen und Rückmeldung._

**Bereinigung** · _Ohne eigenen Auftrag alles aufbewahren. Auftrag, Datum, Person, Zielpfade, aufbewahrte Dateien, Berichtskontrolle und Home-/Registry-Prüfsummen vor und nach dem Aufräumen eintragen._

**Abschluss** · _Absoluter Berichtspfad, tatsächlich entfernte Ressourcen und Grenzen der Nachprüfung. Bei reiner Berichtsablage entfallene Links ersetzen und auf den erforderlichen neuen Lauf hinweisen._

---

## English: request and source state

| Field | Entry |
|---|---|
| Run ID, scenario, start and finish | _to fill_ |
| Maintainer and start approval | _to fill_ |
| Host or Sandbox; OS, architecture, image if used | _to fill_ |
| Level 0 commit and 15-preset matrix hash | _to fill_ |
| Model/runner profile and preflight | _to fill_ |
| Shell, version and actual invocations | _to fill; [examples](shell-examples.md#english) are not evidence of execution_ |
| Time limit, stop rule, actual duration | _to fill_ |
| Isolated test HOME and real home-file hashes before/after | _protected copy: path; public copy: abstract evidence_ |
| Delivery mode and remote check | `LocalImplementation`; _prove no remotes_ |
| Synthetic test data used | _to fill_ |

## English: Level 1/2 layout

| Level | Language | Commit or state | 15 presets: versions and hashes | Result |
|---|---|---|---|---|
| Level 1 – exactly one repository | Coordination | _to fill_ | _to fill_ | _to fill_ |
| Level 2 – one row per language | _to fill_ | _to fill_ | _to fill_ | _to fill_ |

## English: features and tests

Add a separate row for **every language** and each position (A/B 1–5, C/D 1–4). For uncommitted work, state the base commit and hash inventory of the verified local state. Commands, current counts, errors and skips come from this run. Mark earlier tests as historical rather than counting them again. Distinguish runner self-tests, product cases and independent acceptance.

| Language | Position and intake | Commit or verified local state | Test command and count | Passed / Failed / Blocked | Key evidence excerpt and hash |
|---|---|---|---|---|---|
| _to fill_ | 1 – application | _to fill_ | _to fill_ | _to fill_ | _to fill_ |
| _to fill_ | 2 – tests | _to fill_ | _to fill_ | _to fill_ | _to fill_ |
| _to fill_ | 3 – A/B dialogue, C/D web UI | _to fill_ | _to fill_ | _to fill_ | _to fill_ |
| _to fill_ | 4 – A/B TUI, C/D handbook | _to fill_ | _to fill_ | _to fill_ | _to fill_ |
| _to fill_ | 5 – handbook (A/B only) | _to fill_ | _to fill_ | _to fill_ | _to fill_ |

## English: preset coverage

Insert the complete [coverage matrix](preset-coverage-template.md#preset-evidence-fields)
with its run context and all 15 rows for each Level 2 language track. Include
shared Level 1 campaign evidence once and cite its evidence ID from each
affected track. Summarize version and functional evidence in the report or link
to a durable copy so it remains understandable after cleanup of the test HOME.
Record separate evidence for negative gates and identify open or blocked rows.
For catalog submissions, derive the status and any evidenced version relation
using the [runbook](README.md#community-submission-evidence).

## English: human review and accessibility

| Check | Observed result, assistive tools and limit |
|---|---|
| Personal learner review: status, role, steps personally reviewed and differences | _pending or completed with observations and evidence_ |
| A/B per language, feature 4 | _framework and version, terminal, sizes, focus, recovery and restoration_ |
| CLI/dialogue/TUI or HTTP/web: keyboard, text and errors | _to fill_ |
| Screen reader, Braille and text browser where applicable | _record separately, or give a reason for not testing each_ |
| Launch from the delivered package in both languages | _PDF digest, pwsh first, each shell version, initial and target folders, file check, expected and actual output, exit_ |
| [WebCalc C3](scenario-c-webcalc.md) | _Design, narrow layout, focus and announcements. If using WAVE, record browser, versions, errors, contrast errors, alerts and AIM Score for each tested state (initial, success, error, correction)._ |
| Web API (C/D) from the PDF | _pwsh and Bash with curl, local port selection, success, error and correction with HTTP status and body per language_ |
| PDF: source, hash, structure, language, order, links, alternatives | _separate automated structure, visual and practical keyboard checks against the same PDF version_ |
| Untested WCAG 2.2 AA criteria and reason | _to fill_ |

## English: improvements for the next run

Record [where each improvement belongs](README.md#learn-from-each-run). Name the relevant preset for rules that apply across projects and the runbook section or template for field test details.

At scenario closeout, combine [the retrospectives from all language tracks](README.md#learn-from-each-run), merge duplicate observations and keep blocked required evidence visible. Old log paths are optional; the short, sanitized excerpt must make sense without the test HOME. Add one row per relevant observation, or write “no new observation.” Label personal feedback as such and never report a pending review as a result.

| ID, feature, language | Problem and evidence excerpt, source path/hash if available | Reusable rule and nonportable detail | Scenario/platform and decision | Owner, trigger and next check |
|---|---|---|---|---|
| _to fill_ | _to fill_ | _to fill_ | _e.g. Promote or ObserveAgain_ | _to fill_ |

**For the next request:** _only evidenced rule IDs and their scope, or none_. Assess efficiency only after two independent field observations. Git time or volume is not measured active work. No authority to start a new run or change central rules.

## English: assessment and cleanup

**Proved:** _to fill_

**Failed, blocked or not applicable:** _to fill with reasons_

**Comparison with another execution location:** _give separate run ID and differences or N/A_

**Proposed next action:** _to fill; no automatic authority_

**Personal acceptance before closeout** · _Pending / changes requested / accepted. Reviewer, date, scenarios, languages, edition, digests and feedback._

**Cleanup** · _Keep everything without a separate request. Record request, date, requester, target paths, retained files, report check and home/registry digests before and after cleanup._

**Closeout** · _Absolute report path, actual removals and limits on rechecking. For report-only retention, replace obsolete links and explain the need for a fresh run._
