# ABS-DD – Dependabot-Pflege / Dependabot maintenance

## Abschluss für #416 / Closeout for #416

<div lang="de">

Am 16.12.2026 hat der Owner den positiven Pilotversuch verbindlich nach
[#420](https://github.com/hindermath/home-baseline/issues/420) verlagert.
Der Prüfer liest Daten und gibt eine Empfehlung. Automatische Freigaben
bleiben ausgeschaltet. Die Kontosuche ergab nach der letzten Lieferung
keine offenen Dependabot-PRs. Die 16 Einträge unten sind historische Daten.

Beim [Statistik-Preset #20](https://github.com/hindermath/spec-kit-preset-project-statistics-governance/pull/20)
war ein Fall manuell zu prüfen. Der Prüfer blockierte ihn wegen fehlender
Belege und ungeklärter Schutzregeln. Damit gab es eine automatische
Ablehnung, null Freigabeempfehlungen und eine manuelle Lieferung.
Der Owner nahm das Action-Update aus dem Pilotversuch. Nach Prüfung des
Hersteller-Tags, der Zustimmung und der neun erfolgreichen Plattformprüfungen
(CodeQL neutral) erfolgte der Merge ohne Ausnahme von Schutzregeln.
Weder #20 noch #415 belegt einen risikoarmen Patch.

Für den Stand `c6ba0f7c9f5b9c7b7bf71198e8ddb6b2e8106ea5` bestanden
26 GitHub-Prüfungen einschließlich [Windows Assurance](https://github.com/hindermath/home-baseline/actions/runs/49870828393/job/153680268597).
Im freigegebenen lokalen Linux-ARM64-Image (Profil `all`, Kennungen unten)
bestanden 60 Python-Tests, 150 Statistikprüfungen sowie die Werkzeug- und
Härtungstests. Beide GSDB-Vorprüfungen meldeten null offene Punkte.
Das Statistikprotokoll war aktuell. Das Image verwendet .NET SDK 11.0.101
und die Laufzeiten 10.0.16 und 11.0.1. Grype meldete nach dem Neubau
einen kritischen Treffer in einer Go-Moduldatei und 66 hohe Treffer.
Die geprüften HTTP/2-Pfade zeigten keine betroffene Implementierung.
Die Freigabe gilt nur für dieses Image. Die Befunde bleiben dokumentiert.

In Safari 27.3 unter macOS 27.3 bestätigten die Sprachausgabe und die letzte
VoiceOver-Ansage am selben Stand die Navigation mit der Tastatur. Im Rotor,
der Liste der Seitenelemente, führte Control+Option+U über die Überschriften
zu „Einstieg und Auswertung“ (Ebene 2) und danach zu den Sprachabschnitten
(Ebene 3). Die Tabelle meldete drei Spalten und sechs Zeilen. Auf
„NuGet/npm Patch“ folgte „Niedrig nur wenn“ mit dem richtigen Zellinhalt.
Mit Anna allein klang Englisch deutsch. Mit Karen als zusätzlicher
englischer Stimme wechselte die Aussprache automatisch zwischen beiden
Absätzen. Die Einstellungen wurden wiederhergestellt. Die Stichprobe
deckt WCAG 2.2, Kriterien 1.3.1, 1.3.2, 2.1.1, 3.1.2 und 4.1.2 ab.

</div>

<div lang="en">

On 16 December 2026 the owner made the positive pilot a mandatory
[follow-up in #420](https://github.com/hindermath/home-baseline/issues/420).
The collector is read-only. Automatic approval stays disabled.
The account search found no open Dependabot PRs after delivery.
The 16 entries below are historical.

Statistics preset #20 required one manual review. Missing evidence and
unresolved protection checks led to one automatic block, zero approval
recommendations and one manual delivery. The owner excluded the action
update from the pilot. The upstream tag, approval and nine successful
platform checks were verified. CodeQL was neutral. The merge required
no bypass. Neither #20 nor #415 qualifies as a low-risk patch.

At commit c6ba0f7c all 26 GitHub checks passed, including Windows Assurance.
The approved local Linux ARM64 image (all profile) passed 60 Python tests,
150 statistics assertions, toolchain and hardening tests. Both GSDB
preflights returned zero open items. Statistics were current.
The image uses .NET SDK 11.0.101 and runtimes 10.0.16 and 11.0.1.
Grype still reported one critical match in a Go manifest and 66 high
matches. The tested HTTP/2 paths showed no affected implementation.
Approval covers only this image and retains the findings.

On macOS 27.3 with Safari 27.3, speech and VoiceOver output confirmed
keyboard navigation at the same commit. Control+Option+U opened the rotor,
a list of page elements. Heading navigation reached the level 2 learning
section and level 3 language headings. VoiceOver reported three columns
and six rows and read the second column header with the correct value for
the NuGet/npm patch row. English sounded German with Anna alone.
Adding Karen enabled automatic switching between German and English
paragraphs. Settings were restored. This samples WCAG 2.2 criteria
1.3.1, 1.3.2, 2.1.1, 3.1.2 and 4.1.2.

</div>

- Image-ID / Image ID `291c18a12b33c2990c3b987b6dade61dc2e789d300d26dbe0b17e5cba665b536`
- Manifest-Prüfsumme / Manifest digest `sha256:8c2315470d26d4bc2e2bf67464fd8b0e576735f75883e661bdf532bf0041c653`
- Stückliste / Software bill of materials (SHA-256) `47d6be26d26b73e0f5c33fa1418964256b65f7d1ac7a89f1ac476b0338829839`

## Historischer Entwurf / Historical draft

Status: Draft, issue [#416](https://github.com/hindermath/home-baseline/issues/416), 2026-12-15.
Scope: Level 0 policy clarification and read-only prototype; no activation, no merge authority.

<div lang="de">

## Deutsch

### Ausgangslage und Entscheidung

Die vorhandene [Abhängigkeitspflege](../../.github/DEPENDENCY-MAINTENANCE.md),
[Constitution](../../constitution.md), [CI-Budget-Governance](../../specs/029-ci-budget-governance/spec.md),
[Copilot-Review-Governance](../operations/copilot-review-governance.md) und
[ABS-DD-Baseline](../../specs/033-absdd-arm64-baseline/spec.md) bleiben verbindlich.
Die neue Entscheidung ergänzt den bestehenden Prüfablauf, sie ersetzt weder
GSDB noch Schutzregeln. Der [Intake-Serienstand](../../requirements/intakes/series/home-baseline-delivery/manifest.json)
bleibt unverändert; insbesondere wird die gesperrte Position 8 nicht freigegeben.
Eine spätere produktive Implementierung muss vorhandene Intakes abgleichen und
nach Intake-Authoring-/Sequencing-Regeln eingeordnet werden.

Die [Inventur](dependabot-416-inventory.json) erfasst 16 offene PRs aus der
Kontosuche; 15 melden blocked. Die 23 Kern-Repositories ergeben sich aus acht
eigenen Herzensprojekt-Hauptabschnitten und 15 Presets; cc65 und tvision stehen
zusätzlich in der Statistikübersicht. Die Suchergebnisse sind keine Garantie
für nicht sichtbare Repositories. Der alte 15er-Snapshot darf nicht als
Freigabeliste verwendet werden.

### Statistik: Ursache und kontrollierte Reparatur

Der [Windows-Job](https://github.com/hindermath/home-baseline/actions/runs/49220375804/job/151420391395)
von #415 meldet explizit ASCII Statistics Profile 2 drift (Exit 1).
Der PR ändert Projektdatei und Paket-Lockfile, nicht den Ledger. Der
[Renderer](../../scripts/render-project-statistics.ps1) zählt getrackten Text
und sichtbare Nicht-Merge-Aktivität, mit den kanonischen Ausschlüssen. Die
fehlende Aktualisierung nach dem Dependency-Commit erklärt den Befund
plausibel; die genaue Differenz ist noch auf vollständiger Git-Historie zu
reproduzieren. Der Workflow nutzt bereits fetch-depth: 0. Das Gate bleibt rot,
bis die Ableitung nachweislich stimmt. Keine Änderung der Zählmethodik.

1. Vollständigen, sauberen PR-Kandidaten auf exakten Head und Base auschecken.
   Im autorisierten Checkout zuerst die kanonische Vorschau ausführen, dann
   read-only Status (Bash: `bash scripts/render-project-statistics.sh --repo . --dry-run`
   und `--check-only --json`; Windows: `pwsh -NoProfile -File scripts/render-project-statistics.ps1 -Repo . -WhatIf`
   und separat `-CheckOnly -Json`).
2. Nur ein ausdrücklich autorisierter Maintainer-/Agenten-Branch darf nach
   committed Inhaltsänderungen die generierte Statistik schreiben. Keine
   Schreibberechtigung an untrusted PR-Workflows oder Dependabot vergeben.
   Bot-Branches nicht heimlich verändern; bei fehlender Autorisierung
   Reparatur-PR bzw. abgestimmten Wartungskandidaten vorbereiten.
3. Ledger separat committen, den finalen Head erneut vollständig prüfen und
   Bash/PowerShell-Parität, Wiederholbarkeit, Drift-Negativtest und keine
   fremden Änderungen nachweisen. Die interne SourceRevision kann vom
   finalen Head abweichen; sie ist nicht die Merge-Autorisierung.
4. Bei verändertem Base/Head alte Belege verwerfen; Merge-Pfad und
   Statistikaktualität nach Merge auf main nochmals prüfen. Drift auf main
   nur durch einen regulären autorisierten Korrektur-PR beheben. Kein
   automatischer Direktpush, kein Ausschalten des Gates.
   Noch offen: native Reproduktion, Basiswechsel-/Zeitfenster-/Merge-Fälle
   und ein realer aktueller Nachweis in der vorgesehenen ABS-DD-Umgebung.

### Risiko- und Evidenzvertrag (Entwurf)

| Änderung | Niedrig nur wenn | Eskalation |
| --- | --- | --- |
| NuGet/npm Patch | keine Security-/Verhaltensänderung, alle Lockfile- und transitive Änderungen bewertet | unbekannte Auswirkungen, Security, Minor/Major, Downgrade |
| SDK/Runtime | nicht automatisch niedrig | Toolchain, Plattform- und Vertragstests |
| Actions | nicht automatisch niedrig | SHA/Tag, Berechtigungen, Laufzeit, Workflow-Verträge |
| Container | nicht automatisch niedrig | Digest/Image/SBOM, GSDB, Sicherheits- und Sandbox-Prüfung |
| Gruppen | alle Mitglieder einzeln vollständig belegt | höchste Risikoklasse, kein Durchschnitt |

Für #414 stimmt der neue SHA-Pin mit dem Upstream-Tag v5.0.2 überein
([Tag-Referenz](https://github.com/googleapis/release-please-action/releases/tag/v5.0.2)).
Das allein beweist weder Kompatibilität noch Vertrags-/GSDB-Erfüllung.
Die Release-Workflow-Berechtigungen, Pin-Verträge, native Tests und
projektbezogene GSDB-Belege sind separat zu prüfen.

Die [Pilot-Evidenz](dependabot-416-pilot.json) zeigt das Datenformat:
Repository, PR, vollständiger Head/Base, Änderungen mit Versionen/Risiko/Scope,
betroffene Verträge, Quellen und Gate-Ergebnis. Für die spätere Produktivfassung
zusätzlich je Gate Source locator, geprüfter SHA, Zeitpunkt, Exit, Artifact-Digest,
Runner/Plattform, Regeln und Applicability/N/A-Begründung verpflichtend erfassen.
GSDB-Nachweise nach dem bestehenden Assurance-Vertrag heranziehen; historische
Ergebnisse und gewöhnliche Hosted-CI sind kein Ersatz für geforderte ABS-DD-Evidence.

Ein vertrauenswürdiger Read-only-Collector muss die effektiven Regeln
(Rulesets, klassische Branch Protection, Required Checks samt App-ID,
Code Owners, Reviews, Threads, Konflikte, Berechtigung und Merge Queue)
vollständig und frisch erheben. Bei 403/fehlender Information bleibt das
automatisierte Gate unbekannt. Die Browser-Sichtprüfung bestätigte für
home-baseline die erforderliche Zustimmung; dies ist keine reproduzierbare
automatische Datenerhebung. Keine Berechtigungsvergrößerung oder Regeländerung.
Ein Gate gilt nur als pass, wenn sein gültiger Nachweis bzw. ausdrücklich
begründetes N/A durch die geltende Policy bestätigt ist; unbekannt ist nie pass.

### Dry-run und MergeAndSync

Der isolierte [Python-Prototyp](../../scripts/lib/dependabot_decision.py)
entscheidet ausschließlich BLOCK, ESCALATE oder CANDIDATE. Er verarbeitet
keine Tokens, führt keine Netzwerkanfragen aus, schreibt und merged nichts.
Die Belege und die getrennte aktuelle Identität muss ein vertrauenswürdiger
Collector liefern. Der Prototyp validiert keine Echtheit selbst; er ist
kein produktives Merge-Gate. Ein CANDIDATE ist keine Freigabe.
Erst nach dokumentierter Abnahme und gültiger Autorisierung darf ein
bestehender MergeAndSync-Ablauf mit exakter Head-/Base-Prüfung, gültigem
Review und allen Gates die reguläre Merge-Operation durchführen; anschließend
main, Pflichtchecks, Statistik und gegebenenfalls autorisierten Sync prüfen.
Bei Fehlern stoppen, nicht wiederholt blind schreiben.

Pilot #415: überschaubarer Test-SDK-Änderungsumfang, aber Minor statt Patch und
deshalb ausdrücklich nicht als bereits risikoarm akzeptiert. 16 erfolgreiche
Checks, 1 fehlgeschlagen, 2 abgebrochen, 1 neutral; keine Reviews. Drift,
fehlende Zustimmung und weitere unbekannte Belege führen zu BLOCK. Der
erneut abgefragte Head/Base blieb gleich. Vorher: ein manuell zu prüfender PR;
nachher: eine automatisch blockierte Entscheidung, null automatisch
mergefähige Fälle, weiterhin menschliche erforderliche Prüfung. Keine
behauptete Zeiteinsparung; ein tatsächlich risikoarmer grüner Pilot steht aus.

Am 16.12.2026 hat der Maintainer #415 nach 26 erfolgreichen GitHub-Prüfungen
einschließlich Windows Assurance ausdrücklich als Einzelupdate geliefert. Der
Merge `24ef32be4ac6` und der anschließende Home-Runtime-Sync sind bestätigt.
Die Änderung von `Microsoft.NET.Test.Sdk` auf 18.13.0 bleibt ein Minor-Update.
Die Pilotprüfung sucht weiterhin ein vollständiges Beispiel der Risikoklasse
„niedrig“.

Lokaler isolierter Test (Linux-Cloud, Python 3, nicht ABS-DD):
`python3 -m unittest discover -s scripts/tests -p test_dependabot_decision.py -v`
12/12 Testmethoden erfolgreich, einschließlich aller 15 Gates mit fünf
negativen Statusvarianten, stale SHA, Gruppierung, unbekannter Security und
realem BLOCK-Fixture. Kein nativer macOS-/Windows-Nachweis, keine
Repository-Vollvalidierung und kein Flottenrollout.

Automationsempfehlung: je Lauf Live-Scope und aktualisierte Head/Base-Identität
ermitteln; alle Änderungen und unveränderte Pflichtgates prüfen; bei
DRIFT/403/fehlendem Review/unklarer Evidence BLOCK mit Beleg und nächster Aktion;
bei Security, Major, Minor, Actions, SDK, Container oder unklarem Risiko
ESCALATE; CANDIDATE nur als Empfehlung. Kein Merge vor Abnahme dieses Verfahrens;
kein stilles Ändern der Automation.

### Offene Abnahme und Zuständigkeit

- Level 0: kanonischer Intake-/Policy-Abgleich, native Statistikreproduktion,
  Collector, Schema- und Evidenzvalidierung, Dokumentationsindex und
  generierte Skriptreferenz, native Homogeneity-/GSDB-/ABS-DD-Validierung.
- Level 2: projektbezogener Delta-Nachweis, zunächst Test-Pilot und anschließend
  vier .NET-Projekte sowie übrige Herzensprojekte/Preset-Repositories entsprechend
  den geltenden Regeln; Folgeaufträge erst nach Level-0-Entscheidung.
- Maintainer: unabhängige fachliche und Security-Abnahme, Berechtigungsentscheidung
  und Freigabe der Ausweitung. Issue #416 bleibt offen.

</div>

<div lang="en">

## English

Decision draft, not activated. Reuse the current dependency guide, constitution,
CI budget, review governance, statistics renderer, GSDB and ABS-DD baseline.
Do not reorder the existing intake series or unblock position 8. The account
query found 16 open PRs, 15 blocked; this is a snapshot, not an exhaustive
private-repository inventory or authorization.

The Windows Homogeneity job for #415 explicitly failed on Profile 2 drift.
The PR changes tracked dependency files without refreshing the ledger; this
is a plausible cause, pending full-history reproduction. Use the existing
renderer on the exact candidate: preview, check, authorized clean-branch
render, separate ledger commit, full read-only recheck. Keep the existing
method and gates; verify freshness again after base/head changes and on main
after merge. No direct writes from untrusted PR jobs or automatic pushes.

Only fully assessed NuGet/npm patches without security or behavior changes
can be low risk. Changes to SDKs, actions, containers, minor/major versions,
security, uncertain changes and downgrades require escalation. Assess each
group member and use the highest risk. Verify SHA/tag/digest, contracts,
permissions and applicable GSDB/ABS-DD evidence separately.

The JSON fixture records exact PR identity, updates, contracts, gates and
locators. A production collector must establish fresh, independently verified
per-gate source, SHA, timestamp, exit status, artifact digest and platform;
justify N/A under existing policy. A 403 or missing evidence stays unknown.
The browser observation confirms the review requirement, not a repeatable
automated collector. No permission expansion or branch protection change.

The read-only Python prototype produces BLOCK, ESCALATE or CANDIDATE, never
merge authority. Its inputs require an independent trusted collector.
The pilot #415 is a bounded test tooling change but a minor update, and is
BLOCKED by drift, missing review and other missing proof. Twelve isolated
Linux-cloud test methods passed; native platform, ABS-DD and integration
evidence remain open. No time-saving claim; one blocked decision, no approved
merge. A genuinely low-risk successful pilot is still required.

On 16 December 2026 the maintainer delivered #415 as a separately authorized
update after 26 successful GitHub checks, including Windows Assurance. Merge
`24ef32be4ac6` and the subsequent Home Runtime sync were verified. The change
to `Microsoft.NET.Test.Sdk` 18.13.0 remains a minor update. The pilot still
requires a complete example in the low-risk category.

After formal acceptance, use existing MergeAndSync only with fresh identity,
valid review, mandatory evidence and explicit authorization. Verify main
and applicable sync after merge; stop on ambiguity. Adapt the existing
automation only after review, using live scope, highest-risk group evaluation
and explicit BLOCK/ESCALATE/CANDIDATE outcomes. No automated merge,
rollout, policy change, or closure is authorized by this draft.

</div>

## Follow-up 2026-12-15 / Cloud-Nachprüfung

<div lang="de">

Deutsch: Die 16 PRs der Inventur wurden einzeln erneut abgerufen: alle sind offen,
nicht gemerged, mit unverändertem Head/Base. Die [Check-Run-Nachprüfung](dependabot-416-check-reconciliation.json)
hält alle 345 zurückgegebenen Check-Runs (216 success, 55 failure, 50 cancelled,
16 neutral, 8 skipped) anhand Check-ID, App-ID, Head, Name, Status, Abschlusszeit
und Detail-Link fest. Pro PR stimmen total_count und Anzahl der zurückgegebenen
Datensätze überein (100 pro Seite, jeweils weniger als 100). Dies ist keine
Ermittlung der erforderlichen Checks und auch keine Garantie für alte/inzwischen
ersetzte Runs. Mehrere Runs gleichen Namens sind nicht ohne Vertrag gleichwertig.
Die früheren 15 Drift-Nachweise und zusätzlichen Buildfehler sind im
[Issue-Kommentar](https://github.com/hindermath/home-baseline/issues/416#issuecomment-7736959408)
dokumentiert; deren Head/Base stimmen weiterhin mit der Inventur überein.
Auch der sauber wirkende Statistik-Preset-PR #20 hat CodeQL neutral, kein
Freigabenachweis. Klassischer Branch-Schutz für Home Baseline liefert weiterhin
HTTP 403; die zwei sichtbaren aktiven Rulesets allein beweisen nicht alle
wirksamen Anforderungen. Keine neue Freigabe und kein Merge.

Der ergänzte Offline-Prototyp `inspect_check_snapshot` prüft Vollständigkeit
der Beobachtung, Head/Base, eindeutige Check-ID, minimale Provenienz und
nicht erfolgreiche Runs. 16 historische Beobachtungen ergeben BLOCK,
einschließlich #20. Selbst ein vollständig grüner synthetischer Snapshot ergibt
nur OBSERVED_ONLY, nie Pass oder Merge-Autorität. Die 20 isolierten Python-
Testmethoden (12 bisherige + 8 neue) sind im Linux-Cloud-Scratch erfolgreich
ausgeführt. Das Modell authentifiziert weder URLs, Provider noch Zeitangaben,
löst nicht erforderliche Kontexte auf und ist nicht produktiv in CI aktiviert.
Der andere Evaluator behält seine eigenständige Dry-Run-Grenze. Nicht
anwendbare/absichtlich übersprungene Checks dürfen später nur anhand einer
belegten, exakt gebundenen Applicability-Entscheidung bewertet werden,
nicht anhand von neutral/skipped allein; der Prototyp blockiert konservativ.

### Anschlussvertrag für einen vertrauenswürdigen Collector / Collector follow-up

1. Autorisierter read-only Provider-Zugang; Pr-ID, Base/Head und aktuellen
   Zielbranch erfassen, Query-/Zeit-/Versionsbezug und Paging beweisen.
   Bei Zugriffslücke 403, unvollständiger Seite oder Mehrdeutigkeit abbrechen.
2. Aktive Rulesets (einschließlich anwendbarer Vererbung), Branch Protection,
   required check contexts samt erwarteter App, Review policy, Queue und
   Berechtigung ermitteln. Kein bloßer Vergleich der Check-Namen.
3. Exakte aktuelle Runs je erwartetem Kontext und App auflösen; Status,
   Re-Run/Attempt, Merge-Group-/Head-Bindung und Run-/Artefakt-Digests erfassen.
   Neutral, skipped, cancelled, fehlend oder stale sind ohne begründete,
   überprüfte Nichtanwendbarkeit keine Freigabe.
4. Review-Evidence, offene Threads, Pin-/GSDB-/ABS-DD- und Statistik-Evidence
   getrennt erfassen. Authentifizierte Quellen und anwendbare Regeln belegen.
5. Head/Base nach Abschluss erneut abfragen; bei jeder Änderung alle
   betroffenen Belege erneuern. Dry-Run bleibt eine Empfehlung; ausschließlich
   der autorisierte Merge-Prozess darf nach gültiger Freigabe liefern.

Die [Pilot-Architektur aus #418 / Draft #419](https://github.com/hindermath/home-baseline/pull/419)
referenziert die gleiche Wartungsevidenz; keine konkurrierende Statistik oder
Merge-Regel. Der konkrete Profile-2-Reparatur- und native ABS-DD-Nachweis
bleibt offen: HTTPS-Git-Checkout scheitert an TLS-Vertrauen, gh ist nicht
angemeldet; kein bypass. Das Ledger wird nicht manuell angepasst.

</div>

<div lang="en">

English: all 16 previously inventoried PRs remain open and unmerged with identical
head/base. The linked report records 345 returned runs (216 success, 55 failure,
50 cancelled, 16 neutral, 8 skipped), with check ID, app, exact head, state,
completion timestamp and details. Counts match the returned records for each
single page; required contexts and superseded attempts are not resolved. The
15 historical drift findings and additional build failures are linked in the
issue comment above. #20 still has neutral CodeQL. Home Baseline classic branch
protection still returns 403; visible rulesets cannot prove all effective gates.
No approvals or merges. The offline snapshot inspector checks count, identity,
unique IDs, minimum provenance and non-success; all 16 observations BLOCK.
Even a synthetic green result is OBSERVED_ONLY. All 20 isolated Python methods
(12 existing, 8 added) passed in Linux cloud scratch; no authenticated collector,
current required-context resolution, native/ABS-DD evidence or activation.
The future collector must authenticate and paginate, resolve applicable inherited
rules/protection and required contexts against expected app and current attempts,
bind run/artefact digests, independently collect review, threads, pins, GSDB,
ABS-DD and statistics, then re-read head/base and block on drift or unknown.
Explicitly reviewed non-applicability cannot be inferred solely from neutral/skipped.
#419 reuses the same evidence contract; no competing governance. Full checkout
remains blocked by TLS trust and unauthenticated gh; no bypass or manual ledger
adjustment. Full native reproduction and acceptance remain open.

</div>

## Einstieg und Auswertung / Getting started and assessment

<div lang="de">

### Deutsch

Du lernst, wie du die Belege für eine Änderung an einer Abhängigkeit liest.
Eine Abhängigkeit ist ein Paket oder Werkzeug, das ein Projekt verwendet.
Ein Pull Request (PR) schlägt eine Änderung vor. Der Head ist der aktuelle
Commit des Vorschlags, die Base ist der aktuelle Stand des Zielbranches.

Du brauchst Git, Python 3, PowerShell 7 für Profil 2 und die GitHub-CLI
`gh`. Nutze für Live-Abfragen eine bereits berechtigte GitHub-Sitzung. Für
die Übung reicht der festgehaltene [Pilotbefund](dependabot-416-pilot.json)
oder der Test mit Beispieldaten:

```sh
python3 -m unittest discover -s scripts/tests -p test_dependabot_evidence.py
```

Der Test prüft unter anderem einen fehlenden Beleg und einen Check der
falschen GitHub-App. Bei `OK` hat die Test-Sammlung bestanden.
Ausbilder*innen und Ausbildungsbeauftragte können die Lernenden erklären
lassen, welcher Beleg fehlt und warum auch ein grüner Check zum falschen
Commit keine Freigabe ergibt.

Mit Zugang zum Repository liefert der folgende Probelauf JSON. Er liest
GitHub-Daten und protokolliert Blocker als Text.

```sh
python3 -m scripts.lib.dependabot_evidence hindermath/home-baseline 415
```

`BLOCK` und Exitcode 1 bedeuten, dass die Freigabevoraussetzungen nicht
vollständig belegt sind. `http-403` bedeutet, dass der Zugriff auf eine
Quelle fehlt. Geprüfte IDs, Schutzregeln, Checks und Workflow-Versuche stehen
unter `observations`. Artefakt-Prüfsummen aus der GitHub-Antwort sind
Beobachtungen. Die Prüfung des Artefaktinhalts gegen einen verbindlichen
Projektvertrag bleibt separat. Der Statistik-Renderer nutzt regulär das
Commit-Datum der letzten gezählten Änderung als Stichtag. Prüfe den Ledger
mit `bash scripts/render-project-statistics.sh --repo . --check-only --json`.

</div>

<div lang="en">

### English

Learn how to read the evidence for a dependency update. A dependency is a
package or tool the project uses. A pull request (PR) proposes a change.
Its head is the current commit of the proposal. Its base is the current
commit of the target branch.

You need Git, Python 3, PowerShell 7 for Profile 2, and the GitHub CLI
`gh`. Use a GitHub session that already has access for live queries.
For a practice exercise, use the [recorded pilot](dependabot-416-pilot.json)
or run the test with sample data:

```sh
python3 -m unittest discover -s scripts/tests -p test_dependabot_evidence.py
```

The test covers cases such as missing evidence and a check from the wrong
GitHub app. `OK` means the test suite passed. Trainers and training
coordinators can ask learners to identify which evidence is missing and
explain why a successful check on the wrong commit cannot support approval.

With repository access, the following dry run returns JSON. It reads
GitHub data and reports blockers as text.

```sh
python3 -m scripts.lib.dependabot_evidence hindermath/home-baseline 415
```

`BLOCK` and exit code 1 mean the evidence does not establish all approval
requirements. `http-403` means access to a source is missing. The checked
IDs, protection settings, checks, and workflow attempts are in
`observations`. Artifact digests returned by GitHub are observations.
Verifying the artifact contents against a binding project contract is a
separate step. The statistics renderer normally uses the commit date of the
latest counted change as its cutoff. Check the ledger with
`bash scripts/render-project-statistics.sh --repo . --check-only --json`.

</div>

## Bindung der Projektbelege / Project evidence binding

<div lang="de">

Der Zielbranch kann in `.github/dependabot-evidence.json` eine dedizierte
GitHub-App als Aussteller festlegen. Der Collector liest die Datei vom
exakten Base-Commit. Das Format Version 1 enthält `schemaVersion`, `issuer`
mit numerischer `id` und `slug` sowie den erwarteten Check-Namen `context`.
Ein gewöhnlicher GitHub-Actions-Check genügt für diese Rolle nicht.

Der eindeutig zugeordnete, erfolgreiche Check der App trägt als JSON im
Feld `output.summary` einen Beleg mit `schemaVersion`, `repository`, `pr`,
`headSha`, `baseSha`, `updates` und `gates`. Für Statistik, Action-Pins,
Vertragstests, GSDB, ABS-DD und Risikobewertung prüft der Aussteller die
Quellen und die Artefaktinhalte. Jeder Eintrag nennt Status, Begründung,
HTTPS-Quelle und SHA-256. Der Collector prüft die Identität des Ausstellers
und bindet ausstellenden Check, Policy-Prüfsumme und Beleg an das Ergebnis.
Eine fehlende Policy oder ein fehlender App-Beleg blockiert den Dry-Run.
Ein vollständiger risikoarmer Fall kann `CANDIDATE` mit Exitcode 0 liefern.
Die Freigabe und der eigentliche Merge bleiben eigene Schritte.

</div>

<div lang="en">

*The target branch may designate a dedicated GitHub app in
`.github/dependabot-evidence.json`. The collector reads the policy at the
exact base commit. Version 1 contains `schemaVersion`, `issuer` with
numeric `id` and `slug`, and the expected check name in `context`. A generic
GitHub Actions check cannot act as this issuer.*

*In `output.summary`, the uniquely matched successful app check carries JSON
with `schemaVersion`, `repository`, `pr`, `headSha`, `baseSha`, `updates`, and
`gates`. The issuer verifies the source and artifact contents for statistics,
action pins, contract tests, GSDB, ABS-DD, and risk review. Each gate records
its status, reason, HTTPS source, and SHA-256 digest. The collector verifies
the issuer identity and binds the check, policy digest, and receipt to the
result. Missing policy or app evidence blocks the dry run. A complete
low-risk case can return `CANDIDATE` with exit code 0. Approval and the actual
merge are separate steps.*

</div>

<div lang="de">

Liegt laut vollständigem Base-Dateibaum keine Aussteller-Policy vor, kann der
Collector eine bestehende GitHub-Zustimmung des Repository-Owners auswerten.
Voraussetzung ist ein Beleg mit demselben JSON-Vertrag in der Zustimmung
zum aktuellen Head. Die erste Zeile lautet
`<!-- dependabot-project-evidence:v1 -->`, danach folgt das JSON. Der Owner
prüft die verlinkten Eingaben und bestätigt den Beleg mit der Zustimmung.
Der Dry-Run bindet die Review-ID und den SHA-256-Hash des Belegs. Bei
fehlendem Zugriff auf eine vorhandene Policy bleibt die Auswertung blockiert.

</div>

<div lang="en">

*If the complete base tree shows that no issuer policy exists, the collector
can use an existing GitHub approval from the repository owner. The approval
for the current head must contain a receipt using the same JSON contract.
Its first line is `<!-- dependabot-project-evidence:v1 -->`, followed by the
JSON. The owner verifies the linked inputs and attests to the receipt through
the approval. The dry run binds the review ID and the receipt SHA-256 digest.
An existing but inaccessible policy blocks the decision.*

</div>

## Frühere Nachprüfung / Earlier acceptance check

<div lang="de">

Die GSDB-Vorprüfung meldete drei Punkte. Für Home Baseline sind der
gemischte Sprach- und Werkzeugbestand, die Container-Härtung auf Position 7
und das vorgesehene Skript- und Konfigurationsaudit auf Position 13 jetzt
im expliziten [Level-0-Prüfpfad](gsdb-level0-preflight.md) gebunden.
Die beiden Einstiege melden mit dem 15-Preset-Profil jeweils null offene
Vorprüfpunkte. Das prüft die Voraussetzungen und die vorhandenen
Lastenhefte. Für den praktischen Betrieb gelten die offenen
Nachweise und Freigaben aus der Arbeitsreihenfolge.

Der [Windows-Assurance-Lauf](https://github.com/hindermath/home-baseline/actions/runs/49807160736/job/153454203964)
war für den zuvor geprüften PR-Head
`d3e9e3934f26e0c64d39e433147aba9a1bfcb809` erfolgreich.
[Dependabot-Pilot #415](https://github.com/hindermath/home-baseline/pull/415)
lief am Head `e6abf47503a7f553e203bf2dd7d630875a9bf926` mit dem
Collector erneut auf `BLOCK`. Die aktuelle Zustimmung und ein
gebundener Projektbeleg fehlen. Die Prüfung umfasst 16 offene
Dependabot-PRs.

Safari stellte die Überschrift des Lernabschnitts, seine Unterüberschriften
und die verlinkten Belege im Accessibility-Baum bereit. VoiceOver war bei der
Stichprobe eingeschaltet. Die beobachteten Tastaturereignisse bestätigten
weder eine Navigation im VoiceOver-Rotor noch dessen Text- oder Sprachausgabe.
Die praktische Screenreader-Abnahme bleibt deshalb offen.

</div>

<div lang="en">

*The preflight reported three items. Home Baseline now has an explicit
[Level 0 preflight](gsdb-level0-preflight.md) with its mixed language and
tooling scope, the container hardening requirements at item 7, and the
planned script and configuration audit at item 13. Both entry points
return zero open preflight items with the 15-preset profile. This checks
prerequisites and the existing requirements. Operational evidence and
approvals remain governed by the work order.*

*The [Windows Assurance job](https://github.com/hindermath/home-baseline/actions/runs/49807160736/job/153454203964)
passed for the prior PR head
`d3e9e3934f26e0c64d39e433147aba9a1bfcb809`.
[Dependabot pilot #415](https://github.com/hindermath/home-baseline/pull/415)
returned `BLOCK` again at `e6abf47503a7f553e203bf2dd7d630875a9bf926`.
Current approval and a bound project receipt are missing. The inventory
contains 16 open Dependabot PRs.*

*Safari exposed the learning section heading, its subheadings, and the
evidence links in the accessibility tree. VoiceOver was enabled for the
sample. The observed keyboard events did not confirm VoiceOver rotor
navigation, captions, or spoken output. Practical screen reader acceptance
remains open.*

</div>
