# StackLab und SheetLab / StackLab and SheetLab · 1.0.1

[Anleitung / Guide](README.md) · [Quellstand / Source revision](https://github.com/hindermath/home-baseline/commit/531afb04f78c5c2552171eea4ef2a6f1d5efff75) · [Qualifikationsvertrag / Qualification contract](../../architecture/absdd-repository-template-ecosystem.md)

<div lang="de">

## Deutsch

Am 17.12.2026 hat ein zweiter Codex-Prüfer beide Konsolenprojekte technisch angenommen. Er arbeitete ohne Copilot in getrennten Kopien. Die menschliche Freigabe steht aus. Beide Prüf-Repositories sind privat. Die GitHub-Vorlagenfunktion ist aus. Der vollständige Prüfbericht mit Commit-IDs und Laufverweisen liegt jeweils im privaten Pull Request 1. Die ursprünglichen Projekte TinyPl0 und TinyCalc gehören nicht zum Prüfumfang.

### VoiceOver mit Safari und Terminal (Q06)

VoiceOver liest den Bildschirm vor. Der Rotor ist sein Verzeichnis der Seitenelemente. Geprüft wurde auf macOS 27.3 ARM64 mit Safari 27.3, Terminal und .NET SDK 11.0.101.

1. Die README jedes Ziels mit Pandoc aus GitHub-Flavored Markdown in HTML umwandeln. Beispiel für StackLab im Projektordner: `pandoc -f gfm -t html5 -s -M lang=de -M pagetitle=StackLab README.md -o StackLab.html`. Für SheetLab den Namen ersetzen. Die Testseiten lokal öffnen. Der Test betrifft diese HTML-Ausgabe. GitHub kann die Sprachattribute beim Anzeigen von Markdown verändern.
2. In Safari mit Control+Option+U die Überschriften aufrufen. Mit Pos1 und den Pfeiltasten Deutsch und English wählen. Mit Eingabe bestätigen und mit Control+Option+Pfeil rechts weiterlesen. Bei beiden Projekten meldete VoiceOver zwei Überschriften auf Ebene 2, die passenden Einleitungen und jeweils eine Liste mit drei Einträgen.
3. Bei der Kontrollprobe mit Anna allein klang der englische Absatz deutsch. Mit aktivierter Spracherkennung und Karen als zusätzlicher englischer Stimme war bei beiden Projekten im Systemton der automatische Wechsel von Deutsch zu Englisch hörbar. Anschließend wurde die zusätzliche Stimme aus dem Rotor entfernt und der Ausgangszustand wiederhergestellt.
4. Die Programme im Terminal ausführen. Die Eingaben wurden über AppleScript an die laufende Testsitzung übergeben. VoiceOvers letzte Ansage bestätigte bei StackLab nach `?` einen zweisprachigen Korrekturhinweis und nach `2+3` die Zahl 5. SheetLab meldete für `=A1+3`, `?` und den erneuten Versuch nacheinander 13, den zweisprachigen Hinweis und 13. Ein erster fehlgeleiteter Tastaturversuch wurde verworfen.

Die Stichprobe prüft Struktur, Reihenfolge, Tastaturbedienung und Sprachwechsel nach WCAG 2.2, Kriterien 1.3.1, 1.3.2, 2.1.1, 3.1.1 und 3.1.2. Sie belegt keine vollständige AA-Konformität. Ausbildende können Lernende die Ursache des Fehlers erklären und den gültigen Ausdruck selbst wiederholen lassen.

### Zielprüfung und Nachprüfung (Q08 und Q09)

Pro Ziel bestanden drei Prüfungen beim Hochladen und drei beim Pull Request. Nach dem Merge bestanden die drei Tests auf dem Hauptzweig erneut. Jede Runde nutzte Windows Server 2022, macOS 15 und Ubuntu 22.04. Dependabot hat NuGet und GitHub Actions in beiden Zielen erfolgreich geprüft. Kein fehlgeschlagener Test wurde übergangen. GitHub hatte keine Pflichtprüfungen für diese neuen Ziele eingerichtet. Die Überprüfung der Ergebnisse erfolgte vor dem Merge. Beide Hauptzweige wurden danach zusätzlich in ABS-DD ohne Netzwerk geprüft. Die Selbsttests und die Vorprüfung zur sicheren Entwicklung (GSDB) bestanden. Die Statistik war aktuell.

Der separate Prüfer bestätigte nach den Korrekturen die Wertebereiche, die Sprachkennzeichnung und die richtige Quellrevision der Statistik. Bei zwei Commits in derselben Sekunde kann der Statistik-Renderer die falsche Quelle wählen. Vergleiche deshalb die angegebene Revision mit dem letzten inhaltlichen Commit. Der allgemeine Gleichstandsfall ist offen. Der technische Bericht ersetzt keine menschliche Zustimmung. Bei Änderungen an Inhalt, Werkzeugen oder Workflows die betroffenen Prüfungen wiederholen.

</div>

<div lang="en">

## English

On 17 December 2026 a separate Codex reviewer accepted both console starters technically. The reviewer used isolated copies without Copilot. Human acceptance is pending. Both test repositories are private with template mode off. Each private pull request 1 holds the detailed review, commit IDs and run references. The original TinyPl0 and TinyCalc products are outside this scope.

### VoiceOver with Safari and Terminal (Q06)

VoiceOver reads screen content aloud. Its rotor lists page elements. The test used macOS 27.3 ARM64, Safari 27.3, Terminal and .NET SDK 11.0.101.

1. Convert each target README from GitHub-Flavored Markdown to HTML using Pandoc. Run `pandoc -f gfm -t html5 -s -M lang=de -M pagetitle=StackLab README.md -o StackLab.html` in StackLab. Substitute SheetLab for the second project. Open the pages locally. Results cover this HTML output. GitHub may change language attributes when rendering Markdown.
2. In Safari open the headings rotor with Control+Option+U. Use Home and the arrow keys to select Deutsch and English. Press Return and move with Control+Option+Right Arrow. Both projects announced level-two headings, the correct introductions and three-item lists in both languages.
3. With Anna alone, the English control sample sounded German. With language detection on and Karen added as an English voice, system audio confirmed automatic switching from German to English on both pages. The additional rotor voice was removed and the initial state restored.
4. Run both programs in Terminal. AppleScript supplied input to the live test session. VoiceOver's last phrase confirmed a bilingual correction hint for `?` and 5 for `2+3` in StackLab. SheetLab announced 13, a bilingual hint and 13 for `=A1+3`, `?` and a retry. An initial misdirected keystroke was discarded.

This sample covers structure, reading order, keyboard use and language switching under WCAG 2.2 criteria 1.3.1, 1.3.2, 2.1.1, 3.1.1 and 3.1.2. It does not establish full AA conformance. Trainers can ask learners to explain the error and retry a valid expression.

### Target checks and independent retest (Q08 and Q09)

Each repository passed three push checks and three pull request checks. The three tests passed again on the merged main branch. Every round covered Windows Server 2022, macOS 15 and Ubuntu 22.04. GitHub had no mandatory checks configured for the new targets. Results were checked before merging. Dependabot checked NuGet and GitHub Actions successfully in both repositories. No failed test was bypassed. Both merged trees also passed self-tests and secure development preflight (GSDB) in offline ABS-DD. Statistics were current.

After corrections the separate reviewer verified numeric limits, language markup and the statistics source revision. If two commits share a timestamp, the renderer may select the wrong source. Compare its revision with the last content commit. The general tie case remains open. Human acceptance is separate. Repeat affected checks when content, tools or workflows change.

</div>

## SHA-256 der Standardkonfigurationen / Default configuration SHA-256

- StackLab `1bea141ed074a7b2e33ad76fed4adc4ac3d6bd797f6660c8d5729b40f6953da9`
- SheetLab `4b161086bb7708c4d8d969a1ad42888f5eba7bca367ea16479e05cdd91060401`

Die privaten Ziele haben eigene Besitzerangaben und daher andere Prüfsummen. / Private targets have different owner settings and therefore different checksums.
