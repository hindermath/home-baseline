# Validierungsgrenze / Validation boundary

## Lokale Feldtests / Local field tests

DE: Der Offline-Test prüft die getrennte Zählung, Sprachfassungen, identische
Wiederholungen, widersprüchliche Belege, fehlende Worker-Ergebnisse und die
Begrenzung auf Summen. Der Import liest die geprüften Zeilen. Er kann die
fachliche Richtigkeit nach dem Löschen des Testbereichs nicht erneut belegen.
Das Beispiel A–D mit 9 seriellen und 54 parallelen Features ist synthetisch.
Es zählt nicht zum Feldstand. Die echten Zwölf stammen aus drei abgenommenen
Serien. Die Einstufung beruht auf den Einzel- und Seriennachweisen ohne
Kampagnenausführung. Lokale Adapter begrenzen die Aussage über die Presets.

EN: Offline tests cover separate totals, both languages, exact replays,
conflicting records, missing worker results and aggregate-only output.
The importer reads reviewed rows. It cannot verify the original implementation
after cleanup. The synthetic A–D example with 9 serial and 54 parallel features
is excluded. The twelve real features come from three accepted series. Their
classification uses standalone and series evidence outside campaigns. Local
adapters limit claims about preset functionality.

## Erweiterung Version 3 / Version 3 extension

Die zusätzliche Repo-Schätzung verwendet 80 Textzeilen/Arbeitstag für alle
Repositories. Die Fixture-Suite prüft Übernahme und Quellenhashes, gewichtete
Summen statt Faktorenmittelwert, Teilabdeckung, leere und inaktive Repositories,
Zeitzonen, Text-/Binärgrenzen und die verschachtelte private Allowlist.
Alte Tabellenverträge bleiben in denselben Tests enthalten. Die CI-Erstlieferung
erhebt die aktuellen Quellen; die folgenden Ausgangswerte sind historische Belege.

*The repository estimate uses 80 text lines/workday for every repository.
Fixtures cover imports and hashes, weighted totals, partial coverage, empty and
inactive repositories, timezones, text/binary boundaries and nested private
allowlists. Legacy contracts remain tested. Initial CI publication observes
current sources; the original figures below are historical evidence.*

Security-Review: GitHub-Zugriffe sind lesend, Tokens werden nicht ausgegeben,
untersuchte Inhalte nie ausgeführt. Nur strikt typisierte private Summen gelangen
in den Publisher. A11Y: vollständige Texttabelle, benannte Spalte, erklärte
Faktoren und textliche Fehlstellen; DE/EN werden gemeinsam erzeugt.

*Security review: read-only GitHub source access, no token output and no execution
of inspected content. Only strictly typed private totals reach the publisher.
Accessibility: named column, text table, explained factors and explicit gaps;
German and English are generated together.*

## Historischer Ausgangspunkt / Historical starting point

### 2026-10-04: Fallback-Summierung / Fallback summation

Der echte JSON-Parser liefert geordnete Dictionaries. Die Commit-Summierung
liest deshalb die numerischen `changes`-Schlüssel direkt statt über
`Measure-Object`. Regressionstests verwenden den Parser-Ausgabetyp und prüfen
leere Commits, fehlende Änderungszahlen und unvollständige Diffs. Fehlende
Daten bleiben Fehler; ein leerer Commit erzeugt keinen Aktivtag.
Documentation Impact: `UpdateRequired`, Owner hindermath; Leserpfad Methodik
→ Validierungsgrenze; DE/EN-Nachweis hier, Runtime-Modul aus Level 0. Home-Sync
nach geprüfter Lieferung erforderlich, keine Level-2-Verteilung. Erneut prüfen
bei Parser-, GitHub-Diff- oder Zählregeländerungen. Historische Snapshots bleiben
unverändert. Plattformnachweis: lokale macOS-Suite und native PR-Checks.

The real JSON parser returns ordered dictionaries. Commit totals therefore
read numeric `changes` keys directly rather than through `Measure-Object`.
Regression tests use parser-produced objects and cover empty commits, missing
counts and incomplete diffs. Missing data still fails closed; empty commits
create no active day. Documentation impact is UpdateRequired, owned by
hindermath, with this bilingual validation boundary as evidence. Sync the
Level-0 runtime only after verified delivery; do not distribute to level 2.
Reevaluate on parser, GitHub diff or counting-rule changes. Historical
snapshots remain unchanged. Local macOS and native PR checks supply evidence.

Die Ausgangserhebung vom 10. September 2026 liest öffentliche GitHub-Quellen
direkt und bestätigt 93/93/92. Die neun Repository-Identitäten, gepinnten
Quellen und acht historischen ergänzenden PRs stehen im Snapshot. Feature 030
wird ausdrücklich nicht als terminal abgeschlossen gezählt.

*The initial 10 September 2026 collection reads public GitHub sources directly
and confirms 93/93/92. Nine repository identities, pinned sources and eight
historical supplemental PRs are in the snapshot. Feature 030 is explicitly not
counted as terminally completed.*

## Reproduzierbare Prüfungen / Reproducible checks

```bash
bash -n scripts/update-public-speckit-statistics.sh
pwsh -NoProfile -File scripts/tests/test-public-speckit-statistics.ps1
bash scripts/update-public-speckit-statistics.sh --action Validate
bash scripts/update-public-speckit-statistics.sh --action Render --check-only
bash scripts/render-script-reference.sh --check-only
bash scripts/validate-documentation-impact.sh --evidence docs/spec-kit-runs/documentation-impact.json
git diff --check
```

Die Fixture-Suite läuft zuerst auf macOS. Der Workflow `Public Spec Kit statistics`
prüft dieselben Tests und den unveränderten Renderer auf nativen macOS-, Ubuntu-
und Windows-Runnern. Ein erfolgreiches lokales Ergebnis behauptet diese CI-
Ergebnisse nicht vorab; maßgeblich sind die Checks des jeweiligen PR-Heads.

*The fixture suite runs on macOS first. The CI workflow runs the same tests and
renderer check on native macOS, Ubuntu and Windows runners. Local success does
not preclaim CI results; inspect the checks attached to the actual PR head.*

Der monatliche Sammler schreibt ausschließlich über den dafür vorgesehenen PR.
Die Profilübernahme besitzt eigene Offline-Tests für Hashabweichungen, fehlende/
doppelte/vertauschte Markierungen, Idempotenz und unveränderte MOTD-/Randtexte.
Die erstmalige Profiländerung hängt von der Lieferung des Level-0-Exports ab.
Home-Sync, Merges und tatsächliche monatliche Planläufe sind getrennte
Liefer-/Betriebsnachweise und werden nicht durch Fixture-Tests behauptet.

*The monthly collector publishes only through its designated PR. Profile import
has separate offline tests for hash failures, invalid markers, idempotency and
MOTD/surrounding-text preservation. Initial profile delivery depends on the
merged Level-0 export. Home sync, merges and real scheduled executions remain
separate delivery/operational evidence, not fixture-test claims.*
