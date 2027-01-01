# Leere Preset-Abdeckungsmatrix / Blank preset coverage matrix

Diese Matrix wird für jeden Level-2-Sprachpfad eines beauftragten Laufs kopiert. Statuswerte: `bestanden`, `fehlgeschlagen`, `blockiert`, `nicht anwendbar`. Eine Installation allein ist kein Funktionsnachweis. Über A und B zusammen muss jede Zeile mindestens einmal funktional bestanden sein; das Parallel-Preset wird in B und D ausgeführt.

Copy this matrix for each Level 2 language track of a requested run. Use `passed`, `failed`, `blocked` or `not applicable`. Installation alone is not functional evidence. Across A and B, each row must pass functionally at least once; exercise the parallel preset in B and D.

## Laufkontext / Run context

| Feld / Field | Wert / Value |
|---|---|
| Lauf-ID und Szenario / Run ID and scenario | _ausfüllen / fill in_ |
| Ebene, Repository-Kennung und Sprachpfad / Level, repository identifier and language track | _ausfüllen / fill in_ |
| Plattform, OS-Version und Architektur / Platform, OS version and architecture | _ausfüllen / fill in_ |
| Sprache und tatsächlich verwendete Laufzeitversion / Language and runtime version actually used | _ausfüllen / fill in_ |

**DE:** Eine vollständige Matrix je Level-2-Sprachpfad. Gemeinsame Prüfungen
der Level-1-Kampagnensteuerung erhalten einmal eine Beleg-ID und den zugehörigen
Level-1-Paketstand. Die betroffenen Sprachpfade verweisen in ihrer Zeile auf
diesen Beleg und geben ihren eigenen Installationsstand an.

**EN:** Use one complete matrix per Level 2 language track. Give shared
Level 1 campaign checks one evidence ID and record the Level 1 package state.
Each affected track cites that evidence in its row and records its own
installed state.

<a id="preset-evidence-fields"></a>

## Pflichtfelder pro Preset / Required fields per preset

| Preset-ID | Soll-Version / Planned version | Installierte Version, Hash und Quelle / Installed version, hash and source | Geprüfter Aufruf oder Schritt / Tested invocation or step | Erwartete Wirkung / Expected behavior | Beobachtete Wirkung und Ergebnis / Observed behavior and result | Funktionsbeleg / Functional evidence | Prüfgrenze / Evidence boundary |
|---|---|---|---|---|---|---|---|
| constitution-governance | — | — | — | Verfassung und Elternbindung / Constitution and parent binding | — | — | — |
| security-governance | — | — | — | Eingabe-/Ausführungsgrenzen | — | — | — |
| secure-development-assurance-governance | — | — | — | Assurance-Entscheidung | — | — | — |
| architecture-governance | — | — | — | Architekturentscheidung | — | — | — |
| isaqb-architecture-governance | — | — | — | Qualitätsszenario | — | — | — |
| a11y-governance | — | — | — | A11Y-Prüfpfad | — | — | — |
| cross-platform-governance | — | — | — | Plattform-/Testvertrag | — | — | — |
| agent-parity-governance | — | — | — | Agentenflächen-Vergleich | — | — | — |
| model-routing-governance | — | — | — | gebundene Vorprüfung | — | — | — |
| intake-authoring-governance | — | — | — | A/B 5, C/D 4 Lastenhefte / intakes | — | — | — |
| intake-review-governance | — | — | — | semantische Review | — | — | — |
| intake-sequencing-governance | — | — | — | validierte Serie | — | — | — |
| autonomous-run-governance | — | — | — | Featurezustand | — | — | — |
| parallel-autonomous-run-governance | — | — | — | Kampagnenzustand B/D; A/C begründet N/A | — | — | — |
| project-statistics-governance | — | — | — | reproduzierbare Statistik | — | — | — |

Bei 16 Presets diese Pflichtzeile ergänzen. / For 16 presets append this required row.

| Preset-ID | Soll / Planned | Ist und Hash / Installed and hash | Aufruf / Call | Sollwirkung / Expected | Ist / Actual | Beleg / Proof | Grenze / Limit |
|---|---|---|---|---|---|---|---|
| security-scan-governance | — | — | speckit.security-scan-review | Aktuelles Pass je Feature / Current Pass per feature | — | — | — |

**DE:** Für den Ist-Stand den Hash-Typ angeben, etwa Manifest-SHA-256, und die
Beleg-ID oder Fundstelle des gesicherten Installationsmanifests oder Preset-Locks
eintragen. Den Funktionsbeleg mit demselben Paketstand verbinden. Bei einem
Paketwechsel den neuen Stand separat sichern und die betroffenen Prüfungen
eindeutig zuordnen. Fehlende Versionsbindung als `unbelegt` kennzeichnen.
`—` ist ein Platzhalter der leeren Vorlage. Bei begründetem `nicht anwendbar`
den Installationsstand trotzdem erfassen und die Prüfgrenze erklären.

**EN:** State the installed hash type, such as manifest SHA-256, and the
evidence ID or location of the retained installation manifest or preset lock.
Bind functional evidence to that package state. If a package changes, retain the
new state separately and identify which checks used it. Mark missing version
binding as `unverified`. An em dash is a blank template placeholder. When a
check is `not applicable`, still record the installed state and explain the
coverage limit.

## Negativ-Gates / Negative gates

DE: Die [Bash- und PowerShell-7-Beispiele](shell-examples.md) zeigen lesende Status- und Hashprüfungen. Erfasse die tatsächlich benutzte Shell und den ausgeführten Aufruf; ein Beispiel ist kein Nachweis.

EN: The [Bash and PowerShell 7 examples](shell-examples.md#english) show read-only state and digest checks. Record the shell and invocation actually used; examples are not evidence.

| Gate und getrennte Fixture / Gate and separate fixture | Erwarteter Abbruch / Expected stop | Tatsächliches Ergebnis / Actual result | Beleg / Evidence |
|---|---|---|---|
| _auszufüllen / to fill_ | _auszufüllen / to fill_ | _auszufüllen / to fill_ | _auszufüllen / to fill_ |

**DE:** Pro Preset sind Aufruf, Wirkung und Beleg nötig. Ein `blockiert`, `fehlgeschlagen` oder unbegründetes `nicht anwendbar` verhindert die Aussage „alle 15 bestanden“. Beschädige für Negativtests keinen aktiven Lauf.

**EN:** Each preset needs an invocation, observed behavior and evidence. `Blocked`, `failed` or unjustified `not applicable` prevents a claim that all 15 passed. Never damage an active run for a negative test.
