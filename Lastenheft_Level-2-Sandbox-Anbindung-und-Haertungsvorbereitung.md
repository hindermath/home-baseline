<!-- intake-authoring:begin -->
# Lastenheft: Vier vorhandene Level-2-Sandbox-Intakes abgleichen

**Dokumenttyp:** Spec-Kit Intake / Lastenheft

**Stand:** 2026-12-05

**Reihenfolge:** sichtbare Position 8

**Status:** `Blocked` bis zur bestätigten Sandbox Baseline aus Position 7.

## Ziel und Kontext / Goal and context

Die vier vorhandenen Level-2-Intakes werden mit dem bestätigten
Einsatzbereich aus [Position 7](Lastenheft_Secure-Development-Container-Hardening.md)
abgeglichen. Maßgeblich sind Richtlinie Sichere Entwicklung, CL_12,
die [Sandbox-Leitlinie](docs/secure-development/mitgeltende-dokumente/Leitlinie_Sichere-Entwicklungs-Sandbox.md),
der [Prüfvertrag](docs/security/secure-development/README.md) und die
Profilzuweisung je Repository im [Preset-Profilregister](scripts/config/spec-kit-preset-profiles.json).
Ein Preset ist ein wiederverwendbares Paket von Spec-Kit-Regeln. Der lokale
Ist-Stand vom 5. Dezember 2026 beträgt in Home Baseline und in den vier
Zielprojekten jeweils 14 registrierte Presets. Die Abnahme verwendet je Ziel
die aktuelle Profilzuweisung und die tatsächlich installierten Presets.

*Compare the four existing Level-2 intakes with the confirmed scope from
position 7. Apply the shared policy, sandbox guidance, evidence contract and
the profile assigned to each repository. A preset is a reusable package of
Spec Kit rules. The local inventories on 5 December 2026 each showed 14
registered presets. Acceptance uses the current assignment and the installed
presets in each repository.*

## Vorhandene Intakes / Existing intakes

| Projekt / Project | Vorhandener Intake und weitere Behandlung / Existing intake and follow-up |
|---|---|
| TuiVision | [Archivierter Intake](https://github.com/hindermath/TuiVision/blob/756eedb00bfc99cc9907bf55cd0a74c7bca60ffb/requirements/intakes/archive/Lastenheft_Sandbox-gestuetzte-Secure-Development-Haertung.044-sandbox-secure-development-hardening.md) und [Abschluss Feature 044](https://github.com/hindermath/TuiVision/blob/756eedb00bfc99cc9907bf55cd0a74c7bca60ffb/specs/044-sandbox-secure-development-hardening/autonomous-run-state.json), 75/75 Aufgaben. Abschlussnachweis übernehmen und seinen Geltungsbereich angeben. / Carry forward the bounded completion evidence. |
| TinyPl0 | [Archivierter Intake](https://github.com/hindermath/TinyPl0/blob/51a8637fd5d5da4351652c2f17e143888576f28d/requirements/intakes/archive/Lastenheft_Sandbox-gestuetzte-Secure-Development-Haertung.005-sandbox-secure-development.md) und [Abschluss Feature 005](https://github.com/hindermath/TinyPl0/blob/51a8637fd5d5da4351652c2f17e143888576f28d/specs/005-sandbox-secure-development/autonomous-run-state.json), 69/69 Aufgaben. Abschlussnachweis übernehmen und seinen Geltungsbereich angeben. / Carry forward the bounded completion evidence. |
| TinyCalc | Vorhandener Intake `requirements/intakes/active/Lastenheft_Sandbox-gestuetzte-Secure-Development-Haertung.md`. Nur konkrete Abweichungen zur bestätigten Baseline für spätere Aufträge erfassen. / Record only specific gaps for later work. |
| InventarWorkerService | Vorhandener Intake `Lastenheft_Sandbox-gestuetzte-Secure-Development-Haertung.md` an der Repository-Wurzel. Nur konkrete Abweichungen zur bestätigten Baseline für spätere Aufträge erfassen. / Record only specific gaps for later work. |

## Abgrenzung der Build-Nachweise / Build evidence boundaries

Die dokumentarischen Abschlüsse von TuiVision 044 und TinyPl0 005 gelten
für ihren jeweiligen Umfang. Die nativen macOS-ARM64-Builds sind an ihre
jeweils geprüften Stände gebunden: [TuiVision #225](https://github.com/hindermath/TuiVision/pull/225),
[TinyPl0 #148](https://github.com/hindermath/TinyPl0/pull/148),
[TinyCalc #147](https://github.com/hindermath/TinyCalc/pull/147) und
[InventarWorkerService #123](https://github.com/hindermath/InventarWorkerService/pull/123).
Bereits belegte native Builds nicht für diesen Abgleich wiederholen.
Der Image-Build ist davon getrennt. Der [ABS-DD-Buildnachweis](docs/security/secure-development/2026-12-05-absdd-level2-baseline-handoff/project-builds-2026-12-05.md)
belegt die vier Release-Builds für die dort gebundenen Projektcommits.
Diese Builds nicht wiederholen, solange der Nachweis zum geprüften Stand
passt. Tests, Smoke-Checks und Freigaben bleiben getrennt. Position 8
bleibt bis zur bestätigten Übergabe aus Position 7 blockiert.

*Reuse the documentary conclusions of TuiVision 044 and TinyPl0 005 within
their respective scope. Reuse the linked native ARM64 macOS builds for the
revisions they cover; do not repeat them for this comparison. The image
build does not prove product builds. Reuse the four separately recorded
ABS-DD Release builds only within their bound scope. Keep tests, smoke
checks and approvals separate. Position 8 stays blocked until the
confirmed position 7 handoff.*

## Anforderungen und Abnahme / Requirements and acceptance

1. Die bestätigte Übergabe aus Position 7 mit Quellcommit, Image-Identität,
   Plattform, Nutzungsumfang und Entscheidung referenzieren. Bis zur
   dokumentierten Übergabe gilt die bindende Kante `SandboxBaseline` und
   Position 8 bleibt `Blocked`.
2. Je Zielrepository das zugewiesene Profil mit Quelle erfassen. Die tatsächlich
   installierten Presets mit ID, Version und Priorität aus dem lokalen
   Inventar ermitteln. Soll und Ist je Preset vergleichen und Abweichungen
   mit Quelle und Datum dokumentieren. Unbelegte Angaben als `Open` führen.
   Profiländerungen und Installationen brauchen einen eigenen Auftrag.
3. Die vier vorhandenen Intakes mit Projekt, Laufzeit, Build/Test, Mounts,
   Schreibgrenzen, Secrets, Netzwerk, SBOM/Scans, Agenten, Barrierefreiheit
   und dem vorgesehenen Sandbox-Einsatz abgleichen. Für TuiVision und TinyPl0
   die belegten Abschlüsse referenzieren. Für TinyCalc und
   InventarWorkerService konkrete Deltas mit Zuständigkeit als Hinweise auf
   spätere Einzelaufträge dokumentieren. Keine neuen Projekt-Intakes anlegen.
4. Jedes Zielprojekt behält seine eigenen Prüfungen `baseline`, `delta`,
   `closure` und bei Container- oder Toolchain-Wirkung `image-impact`.
   `training` und `mixed` brauchen ein Runbook, `development` ein
   Runbook oder ein begründetes `N/A`. Container-first gilt vor dem ersten
   Agentenaufruf. NIST SSDF und CWE Top 25 bleiben die Basis. Lieferketten-,
   Architektur- und regulatorische Anwendbarkeit wird je Ziel ausgewiesen.
   Jedes Projekt entscheidet über seinen Pilotbetrieb und seine Abnahme.
5. Die Abnahme dokumentiert vier nachvollziehbare Abgleiche mit Soll/Ist
   und Evidenzgrenzen. Ergebnis und Abhängigkeiten stehen als Text auf
   Deutsch und Englisch zur Verfügung. Projektänderungen, Sandbox-Härtung
   und der Start eines Feature-Laufs sind eigene Aufträge.

*Reference the confirmed handoff before proceeding. Compare the assigned
profile with installed preset IDs, versions and priorities for each repository
and document gaps and unknowns. Review the four existing intakes. Carry
forward the two completed features and record concrete gaps for TinyCalc and
InventarWorkerService. Preserve repository-specific assurance and approvals.
Acceptance requires four traceable comparisons and a bilingual text result.*

<!-- intake-authoring:prompts -->
## Copy-Ready Spec Kit Prompts

<!-- spec-kit-command-id: speckit.specify -->
### Specify

```text
$speckit-specify Nutze Lastenheft_Level-2-Sandbox-Anbindung-und-Haertungsvorbereitung.md als verbindliche Eingabe für Position 8. Beginne erst nach bestätigter SandboxBaseline-Übergabe aus Position 7. Spezifiziere den Abgleich der vier vorhandenen Intakes in TuiVision, TinyPl0, TinyCalc und InventarWorkerService. Prüfe je Repository das zugewiesene Profil und die tatsächlich installierten Presets mit ID, Version und Priorität. Halte Soll/Ist-Abweichungen und fehlende Nachweise fest. Trenne native macOS-Builds, ABS-DD-Image-Build und commitgebundene Produkt-Builds im Container. Übernimm die belegten Abschlüsse von TuiVision und TinyPl0 und dokumentiere nur konkrete Deltas für TinyCalc und InventarWorkerService als spätere Einzelaufträge. Erhalte projektspezifische Prüf- und Freigabegrenzen. Kein neuer Projekt-Intake, keine Preset-Installation, keine Sandbox-Änderung und kein Projektrollout.
```

<!-- spec-kit-command-id: speckit.autonomous -->
### Autonomous

```text
$speckit-autonomous Lastenheft_Level-2-Sandbox-Anbindung-und-Haertungsvorbereitung.md deliveryAuthority=LocalImplementation. Nur auf separaten Auftrag nach bestätigter Übergabe aus Position 7 und bestandenem Intake Review ausführen. Begrenze die Umsetzung auf den dokumentarischen Abgleich der bestehenden Intakes einschließlich Profil-Soll/Ist. Keine Projektänderung, Git-Lieferung, Installation, Freigabe und kein Folgefeature.
```

<!-- intake-authoring:end -->
