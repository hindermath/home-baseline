# GSDB-Vorprüfung für Home Baseline / Home Baseline GSDB preflight

<div lang="de">

## Deutsch

Home Baseline ist der Level-0-Quellklon für gemeinsame Werkzeuge. Für
#417 ist der Schwerpunkt ein Python-Kommando, das GitHub-Daten liest.
Das Statistikprofil nutzt PowerShell mit einem Bash-Einstieg. Zum
Repository gehören außerdem Bash- und PowerShell-Verwaltungsskripte
und ein C#/.NET-Wartungswerkzeug. Dieser Mix lässt sich für die
Vorprüfung als **MSL-/Tooling-Mix** einordnen. MSL steht für
speichersichere Programmiersprachen. Die Zuordnung beschreibt die
Werkzeuge und die verwendeten Sprachen.

Der Level-0-Modus prüft für Container-Härtung das [Lastenheft auf
Position 7](../../Lastenheft_Secure-Development-Container-Hardening.md)
und für die vertiefte Skript- und Konfigurationsprüfung das [GSDB-Lastenheft
auf Position 13](../../Lastenheft_Script-and-Config-GSDB-Pruefung.md).
Die Reihenfolge und der jeweilige Freigabestatus stehen in der
[Arbeitsreihenfolge](../../Lastenheft_Abarbeitungsreihenfolge.md).
Hier wird geprüft, ob die vorgesehenen Lastenhefte vorhanden sind.
Ihre fachliche Durchführung und Abnahme sind eigene Nachweise.

```bash
bash scripts/check-gsdb-self-assessment.sh --repo . --level0-source --preset-profile constitution-fifteen-governance-presets --check-only --fail-on-open
```

```powershell
pwsh -NoProfile -File scripts/check-gsdb-self-assessment.ps1 -Repo . -Level0Source -PresetProfile constitution-fifteen-governance-presets -CheckOnly -FailOnOpen
```

Der Modus liest die vorhandenen Quellen im selben Checkout und gibt die
einzelnen Befunde als Text aus.

</div>

<div lang="en">

## English

Home Baseline is the Level 0 source checkout for shared tooling. For #417,
the focus is a Python command that reads GitHub data. The statistics profile
uses PowerShell with a Bash entry point. The repository also contains Bash
and PowerShell administration scripts and a C#/.NET maintenance tool.
The preflight records this mix of languages and tools.

The Level 0 mode checks the [container hardening requirements at item
7](../../Lastenheft_Secure-Development-Container-Hardening.md) and the [GSDB
script and configuration review at item
13](../../Lastenheft_Script-and-Config-GSDB-Pruefung.md). The [work
order](../../Lastenheft_Abarbeitungsreihenfolge.md) records sequencing and
approval status. The preflight checks that the designated requirements
exist. Their execution and acceptance require separate evidence.

Use the commands above in the same source checkout. This read-only mode
prints individual findings.

</div>
