# home-baseline

[Einstieg auf Deutsch](docs/getting-started.md) · [English introduction](README.en.md)

Home Baseline stellt gemeinsame Werkzeuge und Regeln für deine Arbeitsumgebung bereit.
Du arbeitest an der Quelle in `home-baseline-source`. Die verteilten Dateien
im Home-Verzeichnis dienen der täglichen Arbeit.

**Zum ersten Mal hier?** Lerne zuerst [die drei Ebenen und ihre Aufgaben](docs/getting-started.md)
kennen. Dort findest du sieben Projekte mit eigenen Übungen. Für eine Übung in einem
vorhandenen Projekt musst du keinen neuen Arbeitsbereich anlegen.

[Dokumentationsportal nach Aufgabe](docs/README.md)

## Fleet-Standard / Fleet default

DE: Für Level 0 und alle kanonischen Level-1/2-Ziele gilt die [15er-Matrix](scripts/config/spec-kit-constitution-governance-presets.json). Die Preset-Quellrepos bleiben ausgenommen.

EN: Level 0 and all canonical Level 1/2 targets use the [fifteen-preset matrix](scripts/config/spec-kit-constitution-governance-presets.json). Preset source repositories are excluded.

## Frühere Lieferungen / Previous deliveries

Model Routing Governance **0.2.6** und Autonomous Run Governance **0.4.10**:
Diese Lieferung aktualisiert die lokale Preset-Integration und den geprüften
normalen Ausführungspfad. [Nachweis und Grenzen](docs/maintenance/model-routing-v026-installation.md).
This delivery updates the local preset integration and its resolvers; see the
linked evidence and verification limits.

[Veröffentlichungsstatus und Verbesserungen aller 14 Presets](docs/maintenance/preset-release-documentation-closeout-2026-10-24.md):
Nacharbeiten zu #342 und #343. Veröffentlichtes Paket, historischer
Validierungsstand und neuer Dokumentations-PR sind getrennte Zustände.
Dieser Quellenbericht startet keinen Rollout.

[Stabiler 14-Preset-Rollout: historischer Planungsnachweis](docs/maintenance/stable-preset-rollout-2026-10-24.md).
Der dortige Kandidatenstand beschreibt die Vorbereitung; spätere Liefer- und
Sync-Nachweise stehen im zugehörigen PR. Dieser Dokumentationsauftrag führt
den Rollout nicht fort.

[Assurance 0.1.5: Paketkorrektur und Level-0-Rollout](https://github.com/hindermath/home-baseline/blob/main/docs/maintenance/assurance-0.1.5-level0-2026-10-20.md).

[14 README-Patch-Releases / Fourteen README patch releases](docs/maintenance/preset-readme-patch-releases-2026-10-18.md).
Zentrale Quellenbindungen sind aktualisiert; Installation, Home Runtime Sync und Community-Updates bleiben separat.
*Central release bindings are updated; installation, Home Runtime sync and community updates remain separate.*

[Begrenzter Installations-Rollout / Bounded installation rollout](docs/maintenance/preset-readme-patch-rollout-2026-10-18.md):
Level 0 sowie TinyCalc, Show-CommandTui400 und absdd-image-sandbox; Home Runtime folgt nach Level-0-Lieferung. Community bleibt getrennt.
*Level 0 and three named consumers only; Home Runtime follows Level-0 delivery. Community updates remain separate.*

[English version](README.en.md)

`home-baseline` ist die versionierte Level-0-Quelle für einen sicheren,
plattformübergreifenden und agentisch unterstützten Entwicklungsarbeitsplatz.
Sie verwaltet gemeinsame Skripte, Governance, Spec-Kit-Presets,
Dokumentationsregeln und Lernmaterialien. Du brauchst keine Spec-Kit-Erfahrung,
um hier zu beginnen.

## Preset-Versionen in Level 0 / Level 0 preset versions

Die [Standardmatrix](scripts/config/spec-kit-constitution-governance-presets.json) bestimmt den Stand bei Neuinstallationen. Bestehende Repositories werden gesondert aktualisiert. Prüfe [Quellen und Prüfsummen](docs/maintenance/preset-source-lock.json) und [installierte Dateien](docs/maintenance/preset-installed-lock.json) getrennt.

| Preset | Version | Priorität / Priority |
|---|---|---:|
| `constitution-governance` | v0.2.2 | 5 |
| `security-governance` | v0.7.7 | 10 |
| `secure-development-assurance-governance` | v0.1.13 | 15 |
| `architecture-governance` | v0.6.8 | 20 |
| `isaqb-architecture-governance` | v0.2.7 | 30 |
| `a11y-governance` | v0.4.10 | 40 |
| `cross-platform-governance` | v0.2.9 | 50 |
| `agent-parity-governance` | v0.6.1 | 60 |
| `model-routing-governance` | v0.3.2 | 61 |
| `intake-authoring-governance` | v0.3.17 | 64 |
| `intake-review-governance` | v0.2.12 | 65 |
| `intake-sequencing-governance` | v0.4.1 | 66 |
| `autonomous-run-governance` | v0.7.1 | 70 |
| `parallel-autonomous-run-governance` | v0.5.1 | 80 |
| `project-statistics-governance` | v0.1.8 | 90 |

Das [optionale 16er-Profil](docs/man/install-spec-kit-governance-presets.1.md#pilot-16) ergänzt Security Scan Governance v0.2.1 mit Priorität 16 in einer isolierten Testkopie. Der Standard bleibt bei 15. Die drei neuen Befehle werten freigegebene Prüfberichte aus. Die Installation startet keine externen Prüfungen.

Für die Verfassungsprüfung müssen lokale Projekte ohne Remote ausdrücklich registriert sein. In einer lokalen Serie arbeitet ein Worker im selben Arbeitsordner weiter und prüft jede Übergabe. Die Laufstatistik ist optional. Eine zugeordnete Rolle allein belegt keinen Modellzugriff.

[English overview](README.en.md#level-0-preset-versions)

### Frühere Paketstände / Earlier package references

[Archiv-Kompatibilitaet und verifizierte Bindung 0.3.14](docs/maintenance/intake-authoring-v0314-rollout-2026-11-13.md).
Historischer Authoring-Rollout: [begrenzte v0.3.7-Lieferung](docs/maintenance/intake-authoring-v037-rollout.md).
Eine Veröffentlichung belegt keine Installation beim jeweiligen Verbraucher.
[Neue Pakete und begrenzter Rollout](docs/maintenance/preset-documentation-rollout-2026-10-24.md): Level 0, Home Runtime und die drei benannten Piloten; keine weitere Flotte oder Community-Einreichung.

Historischer begrenzter Rollout: [Security 0.7.1, Architecture 0.6.2 und Sequencing 0.2.8](docs/maintenance/preset-patches-bounded-2026-10-10.md).
[Paketbindung, Piloten und verbleibende Schritte](docs/maintenance/coordinated-governance-oct03.md).
Die Installation startet keine Produktimplementierung.

[Jahresprüfung und gestufte Lieferung](docs/maintenance/governance-review-and-rollout.md):
zentrale Baseline/Home Runtime, zwei benannte Piloten, übrige öffentliche Level-2-Repos
erst nach separatem Auftrag, übrige Flotte nach erneutem Auftrag.

## Spec-Kit-Läufe in Repositories und lokalen Feldtests

<!-- public-speckit-runs:begin -->
<div lang="de">

Datenstand öffentlich: 2026-12-07T12:39:02Z; privat: 2026-12-07T12:27:25Z · [Methodik und Beleggrenzen](https://github.com/hindermath/home-baseline/blob/main/docs/spec-kit-runs/README.md)

<table aria-label="Spec-Kit-Läufe und Repository-Schätzungen" lang="de">
<caption>Spec-Kit-Läufe und Repository-Schätzungen</caption>
<thead>
<tr>
<th scope="col">Level</th>
<th scope="col">&#214;ffentliches GitHub-Repository / Gruppe</th>
<th scope="col">Gestartet</th>
<th scope="col">Ausgef&#252;hrt</th>
<th scope="col">Abschluss belegt</th>
<th scope="col">Manuell</th>
<th scope="col">Autonom seriell</th>
<th scope="col">Autonom parallel</th>
<th scope="col">Gemischt</th>
<th scope="col">Nicht eindeutig belegt</th>
<th scope="col">Beschleunigungsfaktor (Repo-Sch&#228;tzung)</th>
</tr>
</thead>
<tbody>
<tr>
<td>0</td>
<th scope="row"><a href="https://github.com/hindermath/home-baseline">home-baseline</a></th>
<td align="right">30</td>
<td align="right">30</td>
<td align="right">29</td>
<td align="right">0</td>
<td align="right">23</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">7</td>
<td align="right">66,8&#215;</td>
</tr>
<tr>
<td>2</td>
<th scope="row"><a href="https://github.com/hindermath/cc65">cc65</a></th>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">73,7&#215;</td>
</tr>
<tr>
<td>2</td>
<th scope="row"><a href="https://github.com/hindermath/tvision">tvision</a></th>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">89,5&#215;</td>
</tr>
<tr>
<td>2</td>
<th scope="row"><a href="https://github.com/hindermath/agent-operations-cockpit">agent-operations-cockpit</a></th>
<td align="right">5</td>
<td align="right">5</td>
<td align="right">5</td>
<td align="right">1</td>
<td align="right">4</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">162,9&#215;</td>
</tr>
<tr>
<td>2</td>
<th scope="row"><a href="https://github.com/hindermath/InventarWorkerService">InventarWorkerService</a></th>
<td align="right">2</td>
<td align="right">2</td>
<td align="right">2</td>
<td align="right">0</td>
<td align="right">1</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">1</td>
<td align="right">31,5&#215;</td>
</tr>
<tr>
<td>2</td>
<th scope="row"><a href="https://github.com/hindermath/TinyCalc">TinyCalc</a></th>
<td align="right">7</td>
<td align="right">6</td>
<td align="right">6</td>
<td align="right">0</td>
<td align="right">1</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">5</td>
<td align="right">50,6&#215;</td>
</tr>
<tr>
<td>2</td>
<th scope="row"><a href="https://github.com/hindermath/TinyPl0">TinyPl0</a></th>
<td align="right">6</td>
<td align="right">6</td>
<td align="right">6</td>
<td align="right">0</td>
<td align="right">4</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">2</td>
<td align="right">38,6&#215;</td>
</tr>
<tr>
<td>2</td>
<th scope="row"><a href="https://github.com/hindermath/TuiVision">TuiVision</a></th>
<td align="right">47</td>
<td align="right">47</td>
<td align="right">47</td>
<td align="right">0</td>
<td align="right">20</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">27</td>
<td align="right">91,6&#215;</td>
</tr>
<tr>
<td>2</td>
<th scope="row"><a href="https://github.com/hindermath/absdd-image-sandbox">absdd-image-sandbox</a></th>
<td align="right">4</td>
<td align="right">4</td>
<td align="right">3</td>
<td align="right">0</td>
<td align="right">2</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">2</td>
<td align="right">71,4&#215;</td>
</tr>
<tr>
<td>2</td>
<th scope="row"><a href="https://github.com/hindermath/Show-CommandTui400">Show-CommandTui400</a></th>
<td align="right">2</td>
<td align="right">2</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">0</td>
<td align="right">2</td>
<td align="right">148,2&#215;</td>
</tr>
<tr>
<td></td>
<th scope="row"><strong>&#214;ffentliche Level-2-Repositories gesamt</strong></th>
<td align="right"><strong>73</strong></td>
<td align="right"><strong>72</strong></td>
<td align="right"><strong>69</strong></td>
<td align="right"><strong>1</strong></td>
<td align="right"><strong>32</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>39</strong></td>
<td align="right"><strong>69,9&#215;</strong></td>
</tr>
<tr>
<td></td>
<th scope="row"><strong>&#214;ffentliche Level-0-/2-Repositories gesamt</strong></th>
<td align="right"><strong>103</strong></td>
<td align="right"><strong>102</strong></td>
<td align="right"><strong>98</strong></td>
<td align="right"><strong>1</strong></td>
<td align="right"><strong>55</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>46</strong></td>
<td align="right"><strong>69,4&#215;</strong></td>
</tr>
<tr>
<td></td>
<th scope="row"><strong>Private GitHub-Repositories gesamt</strong></th>
<td align="right"><strong>24</strong></td>
<td align="right"><strong>24</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>24</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>68,7&#215; (34/112 Repos)</strong></td>
</tr>
<tr>
<td></td>
<th scope="row"><strong>Alle erfassten Repositories gesamt</strong></th>
<td align="right"><strong>127</strong></td>
<td align="right"><strong>126</strong></td>
<td align="right"><strong>98</strong></td>
<td align="right"><strong>1</strong></td>
<td align="right"><strong>55</strong></td>
<td align="right"><strong>24</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>46</strong></td>
<td align="right"><strong>69,1&#215; (44/122 Repos)</strong></td>
</tr>
<tr>
<td></td>
<th scope="row"><strong>Lokale Feldtests (2026-12-27)</strong></th>
<td align="right"><strong>12</strong></td>
<td align="right"><strong>12</strong></td>
<td align="right"><strong>12</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>12</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right">N/A</td>
</tr>
<tr>
<td></td>
<th scope="row"><strong>Alle Feature-L&#228;ufe gesamt</strong></th>
<td align="right"><strong>139</strong></td>
<td align="right"><strong>138</strong></td>
<td align="right"><strong>110</strong></td>
<td align="right"><strong>1</strong></td>
<td align="right"><strong>67</strong></td>
<td align="right"><strong>24</strong></td>
<td align="right"><strong>0</strong></td>
<td align="right"><strong>46</strong></td>
<td align="right">N/A</td>
</tr>
</tbody>
</table>

Feldtests zählen pro Feature einmal. Der Beschleunigungsfaktor gilt nur für die Repository-Zeilen.

Ausführungsarten teilen ausschließlich Ausgeführt auf. Private ungeprüfte Kandidaten: 0; nicht mitgezählt.

Repo-Schätzung gegenüber 80 Textzeilen/Arbeitstag; × bedeutet Faktor. Gesamter Textbestand und Git-Aktivtage, einschließlich importierter Inhalte und Repos ohne Spec-Kit-Läufe; keine gemessene KI-Zeitersparnis. Summen sind nach Repo-Aktivtagen gewichtet; bei Lücken zeigt N/M die Abdeckung.
Statistik-Quellstände öffentlich: 2026-11-23 bis 2026-12-07; privat: 2026-11-14 bis 2026-12-07. Vorhandene Werte behalten ihren Quellstand; [Berechnungsbelege und Lücken](https://github.com/hindermath/home-baseline/blob/main/docs/spec-kit-runs/README.md).

</div>
<!-- public-speckit-runs:end -->

## Sicher starten

Arbeite für Änderungen, Commits, Pull Requests und Pushes immer im dauerhaften
Checkout `~/home-baseline-source`. Das Home-Verzeichnis `~/` enthält nur die
ausgewählte **Home Runtime**, also betriebliche Kopien und maschinenlokalen
Zustand. Es ist keine zweite Level-0-Quelle.

Vor einem schreibenden Wartungslauf zuerst die Vorschau verwenden:

```bash
# macOS oder Linux: prüft und zeigt geplante Änderungen
bash scripts/maintain-agentic-workspace.sh --dry-run
```

```powershell
# Windows mit PowerShell 7: prüft und zeigt geplante Änderungen
pwsh -NoProfile -File scripts/maintain-agentic-workspace.ps1 -WhatIf
```

Die Vorschau kann sichere Remote-Abfragen ausführen, verändert aber keine
Arbeitsdateien. Prüfe das textorientierte Ergebnis und die genannte nächste
Aktion, bevor du einen echten Lauf autorisierst.

### Copilot-Review-Governance sicher voranzeigen

Der geschlossene Acht-Ziel-Vertrag kann lokal mit Fixture-Evidence geprüft
werden. Dieser Einstieg schreibt weder zum Provider noch zu Git oder Home:

```bash
bash scripts/manage-copilot-review-governance.sh --action preview --dry-run \
  --desired-state scripts/config/copilot-review-governance-desired-state.json \
  --inventory scripts/tests/copilot-review-governance/fixtures/vertical-slice/home-baseline-green.json \
  --output .specify/runtime/copilot-review-governance-preview.json
```

Details: [Quickstart](specs/031-github-copilot-review-governance/quickstart.md),
[Manpage](docs/man/manage-copilot-review-governance.1.md) und
[Betriebsführung](docs/operations/copilot-review-governance.md).

## Wähle deinen Leserpfad

| Du möchtest ... | Einstieg | Nächste Aktion |
|---|---|---|
| lernen oder neu beginnen | [Lernpfad](docs/learning-units/START-HERE-FUER-LERNENDE.md) | Beruf, Lehrjahr und erste Unit auswählen |
| sichere Tests als Übung durchführen | [Angeleiteter Integrationstest](docs/runbooks/security-baseline-integration-test.md) | Isolierten Lernpfad und Berichtsvorlage lesen; erst nach Freigabe starten |
| alle Spec-Kit-Presets in einem Praxislauf prüfen | [Preset-End-to-End-Runbook](docs/runbooks/preset-e2e/README.md) | A–D, Host/Sandbox und leere Vorlagen lesen; Lauf nur nach Maintainer-Auftrag |
| den Workspace täglich pflegen | [Wartung](docs/maintenance/README.md) | Plattform wählen und Vorschau ausführen |
| als Maintainer oder KI-Agent arbeiten | [Source und Home Runtime](docs/architecture/source-and-home-runtime.md) | kanonischen Änderungsort und Sync-Bedarf bestimmen |
| prüfen oder Fehler analysieren | [Prüfung und Fehleranalyse](docs/troubleshooting/README.md) | Head, Evidence und Proof-Grenze feststellen |

Der ausführliche
[Effizienzleitfaden](docs/maintenance/agentic-workspace-efficiency-guide.md)
verbindet diese vier Leserpfade mit sicheren Befehlen, Evidence und klaren
Stop-Grenzen.

## Lokales Modell-Routing für KI-Agenten

**Modell-Routing** bedeutet: Eine stabile Arbeitsrolle wie
`frontier-reasoning` oder `fast-mechanical` wird auf ein Modell abgebildet, das
das lokal installierte Agentenprogramm tatsächlich anbietet. Fachliche
Spec-Kit-Artefakte nennen deshalb Rollen, keine vergänglichen Modellnamen.

Das Standardprofil enthält `model-routing-governance`. Das Preset auf Priorität `61` erkennt
lokale Harness-Fähigkeiten, zum Beispiel über Codex oder Antigravity. Es
veröffentlicht keine Modellliste und übernimmt keine Zugangsdaten. Die konkrete
Auswahl bleibt als `machineLocal`-Konfiguration auf dem jeweiligen Rechner.
Unbekannte oder mehrdeutige Zuordnungen werden blockiert und niemals geraten.

```bash
# Nur lesen: installierte Harness-Fähigkeiten und lokale Bindung prüfen
bash scripts/resolve-model-routing.sh -Action Status -Harness Codex \
  -RoutingRoot .specify/presets
```

```powershell
# Ausdrücklich lokal aktualisieren; keine Repository-Datei wird geändert
pwsh -NoProfile -File scripts/resolve-model-routing.ps1 `
  -Action Refresh -Harness Codex -RoutingRoot .specify/presets
```

Im JSON-Feld `accessEvidence` zeigt `profile` den Profilstatus und
`roleBinding` die Rollenbindung. Auch bei `Aligned` bleiben `authentication`
und `modelAccess` auf `NotChecked`. Eine echte Modellanfrage braucht eine
eigene Freigabe und kann Kontingent verbrauchen.

Der Ein-Kommando-Wartungslauf führt nach der Toolchain-Prüfung nur den
read-only Status aus. Ein Refresh braucht eine aktuelle lokale Autorisierung.
Autonome Presets dürfen Modelle ausschließlich an validierten Phasengrenzen in
einem neuen Prozess wechseln. Delivery- und Provider-Rechte entstehen dadurch
nicht.

Die sechs MSL-Host-Toolchains folgen stabilen Hersteller-Releases. Ein begrenzter
Lauf verwendet `--msl-only` beziehungsweise `-MslOnly`; zuerst Vorschau lesen.
[Quellen, Benutzerumgebung und Pruefgrenzen](docs/maintenance/msl-toolchains.md).

*The six MSL host toolchains follow stable upstream releases. Use `--msl-only`
or `-MslOnly` for bounded maintenance and review its preview first.
See the linked reference for sources, user environment and proof limits.*

Danach folgt die neue Storage-Stufe: `Safe` inventarisiert und bereinigt
verifizierte Level-2-Buildausgaben und ausgewählte Caches; bei weniger als 15
Prozent freiem Speicher greift Pressure Mode. `Deep` benötigt für einen echten
Lauf eine eigene Bestätigung, `scripts-only` verwendet `None`. Kuratierte
Non-MSL-Adapter schützen die Begründungen und Build-Evidence von `cc65` und
`tvision`; Container-Volumes bleiben immer unberührt. Details stehen im
[Wartungsportal](docs/maintenance/README.md#storage-bereinigung).

Das vollständige [Dokumentationsportal](docs/README.md) ordnet alle Themen und
kanonischen Quellen ein. Die [Skriptreferenz](docs/scripts/reference.md) listet
die verfügbaren Befehle, Plattformen und sicheren Prüfmodi.

### CI-Budget-Governance sicher voranzeigen

Der lokale CI-Gate (eine profilgebundene Prüfentscheidung) zeigt Profil,
ausgewählte Prüfungen, Blocker, Gate-Set-Hash und das spätere Evidence-Ziel an,
ohne eine Evidence-Datei oder ein Repository zu ändern:

```bash
bash scripts/maintain-agentic-workspace.sh --ci-gate --dry-run
```

```powershell
pwsh -NoProfile -File scripts/maintain-agentic-workspace.ps1 -CiGate -WhatIf
```

Fehler enden fail-closed mit einer nächsten Aktion. Aktionen-Minuten und
Copilot-Review-Verbrauch bleiben getrennte Kostenkategorien. Die vollständige
Bedienung, Evidence-Prüfung, Exitcodes und Stufe-A-Grenze stehen in der
[Skriptreferenz](docs/scripts/reference.md).

*Preview is read-only. A real local gate may write only machine-local success
evidence after stable HEAD and hash checks; it never means remote convergence.*

### Stage-B-Flottenrollout sicher voranzeigen

Stage B verteilt die akzeptierte CI-Budget-Governance seriell über die
autorisierte Flotte. Die erste Aktion bleibt schreibfrei:

```bash
bash scripts/maintain-agentic-workspace.sh --stage-b-action preflight --dry-run
```

```powershell
pwsh -NoProfile -File scripts/maintain-agentic-workspace.ps1 -StageBAction Preflight -WhatIf
```

Aktuell ist nur `Preflight` operativ implementiert. `Validate`, `Deliver`,
`Resume` und `Verify` enden bis zu ihrer vollständigen Implementierung
fail-closed mit `Blocked` und Exitcode `1`; sie melden keinen Erfolg und führen
keine Delivery aus. [Quickstart](specs/030-stage-b-rollout/quickstart.md) und
[Manpage](docs/man/maintain-agentic-workspace.1.md#stage-b-flottenrollout-stage-b-fleet-rollout)
erklären Evidence, Exitcodes, Review/Bypass-Grenze und die getrennte G4-Folge.

*Stage B rolls out the accepted governance serially. Preview is read-only. Only
Preflight is operationally implemented now; Validate, Deliver, Resume, and
Verify fail closed with `Blocked` and exit code `1` until fully implemented and
perform no delivery.*

## Voraussetzungen

- Git und ein persönliches oder institutionelles Git-Repository;
- auf Windows PowerShell 7, auf macOS/Linux Bash;
- `gh` für GitHub oder `glab` für GitLab nur dann, wenn du diese Plattform nutzt;
- Python 3 und `pwsh` für die vollständigen Governance-Prüfungen;
- für agentische Arbeit an Secure-Trader-Systemen eine freigegebene Sandbox.

Die ausführliche Installation steht unter
[Erste Schritte](docs/getting-started.md). GitHub ist ein mögliches Profil,
aber keine allgemeine Voraussetzung für Lernende.

## Sicherheits- und Zugänglichkeitsgrenzen

- `Programmierung #include<everyone>` gilt für Dokumentation, CLI und UI.
- Nutzerseitige Inhalte folgen Deutsch zuerst, Englisch danach, CEFR B2 und
  anwendbaren Kriterien der WCAG 2.2 AA.
- Geheimnisse, produktive Daten und persönliche absolute Pfade gehören nicht in
  Commits oder veröffentlichbare Evidence.
- Agentische Arbeit an Secure-Trader-Systemen läuft container-first in einer
  freigegebenen Sandbox.
- Wartungsskripte committen, pushen oder mergen nicht selbst in Ziel-Repositories.
- Remote- oder Adminrechte entstehen nur durch eine aktuelle ausdrückliche
  Autorisierung.

Für den Einstieg in sichere Programmierung siehe den
[Praxisleitfaden](docs/secure-development/praxisleitfaden-sichere-entwicklung.md)
([English version](docs/secure-development/praxisleitfaden-sichere-entwicklung.en.md)).
*For an introduction to secure coding, read the linked practice guide.*
Weitere Nachweise stehen in der [Sicherheitsdokumentation](docs/security/README.md),
[A11Y für die Wartungs-TUI](docs/accessibility/maintenance-tui.md) und
[Dokumentations-Governance](docs/documentation-governance.md).

## Source, Runtime und lokaler Zustand

Die drei Distributionsklassen verhindern, dass Quelle, betriebliche Kopie und
private Maschinendaten verwechselt werden:

- `homeRuntime`: wird kanonisch in Level 0 geändert und anschließend
  manifestgesteuert nach `~/` synchronisiert;
- `sourceOnly`: wird direkt aus `~/home-baseline-source` gelesen und benötigt
  keinen Home-Sync;
- `machineLocal`: bleibt ausschließlich auf der Maschine und erhält keine
  implizite Remote-Autorität.

Die vollständige Erklärung mit Ownern, Sync-Triggern und Container-Grenze steht
unter [Source und Home Runtime](docs/architecture/source-and-home-runtime.md).
Konkrete Runtime-Mitglieder werden aus
[`scripts/config/home-sync-manifest.json`](scripts/config/home-sync-manifest.json)
abgeleitet.

In der ABS-DD-Sandbox bleibt der allgemeine schreibende Home-Sync gesperrt. Der
explizite Runtime-only-Modus verteilt nur `homeRuntime` nach `/home/adedev` und
überspringt Pull, Commit, Git-Konfiguration und Git-Identität:

```bash
bash ~/home-baseline-source/scripts/sync-home.sh --runtime-only
```

*Inside the ABS-DD sandbox, general writing Home sync remains blocked. The
explicit runtime-only mode distributes only `homeRuntime` into `/home/adedev`
and skips pull, commit, Git configuration, and Git identity.*

## Änderungen beitragen

1. `AGENTS.md` und die Constitution lesen.
2. Auf einem aktuellen `codex/`- oder nummerierten Feature-Branch arbeiten.
3. Vor Änderungen den sicheren Prüfmodus des betroffenen Skripts verwenden.
4. Genau eine Documentation-Impact-Entscheidung dokumentieren.
5. Betroffene Tests, Links, Sprachpartner, A11Y- und Sicherheitsprüfungen ausführen.
6. Pull Request gegen den kanonischen Default-Branch erstellen.

Weitere Einzelheiten stehen im
[Maintainer- und Agentenpfad](docs/architecture/source-and-home-runtime.md#maintainer-und-ki-agenten)
und in den [Repository Guidelines](AGENTS.md).

<!-- BEGIN spec-kit-diagrams-completion -->
## Diagramme und Ergebnisberichte / Diagrams and outcome reports

[Mermaid- und Abschlussbericht-Regeln](docs/spec-kit-diagrams-and-completion-reports.md)
führen vom neuen Lastenheft zum belegten Feature-Ergebnisbericht. / The linked
rules explain accessible intake diagrams and evidence-based feature reports.
<!-- END spec-kit-diagrams-completion -->
Statistik-Pilot / Statistics pilot: [Installationsstand und Grenzen](docs/maintenance/project-statistics-installation-v010.md).
Früherer Verfassungs-Pilot / Historical constitution pilot – [damals optionales 15er-Profil und Installation](docs/maintenance/constitution-governance-installation-v013.md).
Statistik-Rollout / Statistics rollout: [Abschluss der sechs Level-2-Repositories](docs/maintenance/project-statistics-rollout-closeout-v010.md).
