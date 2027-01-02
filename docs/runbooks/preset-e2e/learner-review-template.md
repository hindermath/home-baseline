# Leeres Lernprüfblatt / Blank learner review sheet

Das Blatt wird **vor einer späteren Bereinigung** in einem freigegebenen lokalen Testprojekt ausgefüllt. Es ist keine Test- oder Sicherheitsfreigabe. Der vollständige Flottentest bleibt eine Maintainer-Aufgabe.

Complete this sheet **before later cleanup** in an approved local test project. It is not a test or security approval. The full fleet test remains a maintainer task.

| Feld / Field | Eintrag / Entry |
|---|---|
| Run-ID, Szenario und Sprache / Run ID, scenario and language | _auszufüllen / to fill_ |
| Prüfende Person und Rolle / Reviewer and role | _auszufüllen / to fill_ |
| Geprüfter Commit oder lokaler Stand und Umgebung / Commit or local state and environment | _auszufüllen / to fill_ |
| Persönliche Lernprüfung / Personal learner review | _ausstehend oder Datum und selbst geprüfte Schritte / pending or date and steps personally checked_ |
| [Persönliche Abnahme / Personal acceptance](acceptance.md) | _ausstehend, Änderungen gewünscht oder ausdrücklich abgenommen, jeweils Fassung und Datum. Löschen separat beauftragen. / Pending, changes requested or explicitly accepted, with revision and date. Request deletion separately._ |
| Betreuung oder freigegebenes Beispiel / Supervision or approved example | _auszufüllen / to fill_ |

## Deutsch: geführte Schritte

1. Finde die fünf Lastenhefte für A/B oder die vier für C/D. Erkläre die Reihenfolge und welche Nachweise das Handbuch voraussetzt.
2. Suche die Rechenlogik und den zugehörigen Unit-Test. Rechne `6 + 2` und `1 / 2` selbst nach.
   - Prüfe vor dem Start den [Rechnernamen](shell-examples.md#host-check). Arbeitest du auf dem Host oder im Container? Vergleiche den vollständigen Paketpfad.
   - Notiere je Ausgabe und Sprache, wo die Voraussetzungen stehen und wo der erste Start folgt. Kommst du vom Inhaltsverzeichnis und vom Schnellstart zu allen Prüfungen? Halte bei fehlendem Ziel vor dem Start an.
   - Kopiere jeden Block einzeln in die angegebene Shell. Prüfe auch Dialog, Formular und Rückgabecode. Trenne das Ergebnis, die Fehlermeldung und die Zahl für den Programmstatus. Vergleiche bei Webanfragen zusätzlich den HTTP-Status. Notiere jeweils Fehler und Korrektur.
3. Führe einen dokumentierten Integrationstest aus. Notiere Shell, Befehl, erwartetes und tatsächliches Ergebnis. Nutze bei Bedarf die [Bash- und PowerShell-7-Beispiele](shell-examples.md).
4. Vergleiche bei A/B den Befehl, den Dialog und das Formular mit derselben Rechnung. Prüfe in der TUI die Fokusfolge und korrigiere `6 / 0` zu `6 / 2`. Bei C/D prüfe die Korrektur im Browser und über HTTP. Wenn ein Hilfsmittel nicht verfügbar ist, notiere `nicht geprüft` mit Grund.
   - **[HTTP-01 (C/D)](shell-examples.md#service-check)**. Wie erkennst du, ob dein Paket schon läuft? Wann darfst du es einmal starten? Was tust du bei „Adresse belegt“? Welchen Dienst darfst du beenden?
   - **Tastaturübung (A–D)** · Erkennst du am Titel das Ziel? Erkläre vor der Eingabe, wo du beginnst, woran du den Fokus erkennst und welche Tasten du nacheinander, mehrfach oder zusammen drückst. Probiere die Schritte aus PDF und QuickStart am Programm aus. Notiere Abweichungen bei Fokus, Ergebnis, Korrektur und Rückweg.
   - **TUI-01 (A/B)**. Finde im Formular die Tasten für Feldwechsel, Auswahl, Berechnen, Zurücksetzen und Beenden. Was passiert beim Drücken? Bleiben die Hinweise auch im schmalen Fenster und bei einem Fehler lesbar?
5. Finde die textorientierte Handbuchquelle und das PDF. Prüfe, ob beide denselben Funktionsstand erklären und Deutsch vor Englisch steht.
   - **[PS-01](shell-examples.md#ps-01) (A–D)**. Öffne PowerShell 7. Prüfe mit `Get-Command` die Befehle aus dem Schnellstart und dem PDF. Steht bei jedem Befehl unter `CommandType` der Wert `Cmdlet`? Probiere die Schritte im Paket aus.
   - **PDF-01 (A–D)**. Wechsle oben die Sprache. Öffne ein Kapitel über das Inhaltsverzeichnis auf Seite 1 und springe per Tastatur zurück. Folge der Übung nur mit dem Handbuch. Zeige vor jedem Schritt, welches Ergebnis du erwartest. Kannst du den Fehler selbst korrigieren und das Programm beenden? Notiere bei Unklarheiten Seite, Bedienweg und fehlenden Hinweis.
   - **[Lernteil](../../programming-handbooks.md)**. Öffne die Übungskopie über den Schnellstart. Sage das Ergebnis vorher, ändere den Code und starte neu. Welche Werte zeigt der Debugger? Vergleiche die Textausgabe mit den Lösungen am Ende. Stelle den Ausgangsstand wieder her. Notiere System, Editor und offene Schritte.
   - **Einstieg und Vertiefung** · Findest du ohne Vorwissen den Sprachordner und kannst du fremde Arbeit schützen? Wo setzt du vor dem Start die Eingaben? Zeige den Halt in VS Code und im Terminal getrennt. Ändere einen Wert, erkläre Diagnose und Ergebnis und entferne die Diagnose. Nenne den ersten unklaren Schritt. Halte eigene Tests, Prüfungen durch Lernende und offene Wege getrennt fest.
   - **Warnung im Debugger** · Findest du die Erklärung vor dem nächsten Befehl? Zeige, was du eingibst und was du nur liest. Welcher Haltegrund und welche Stelle bestätigen den Treffer? Was tust du, wenn das Programm weiterläuft, du selbst anhältst oder es schon beendet ist?

6. Schreibe eine Frage, eine Abweichung oder `keine beobachtete Abweichung`. Sage ausdrücklich, was du selbst geprüft hast. Wenn eine Anleitung nicht funktioniert oder schwer zu finden ist, notiere Stelle, Schritt und Ergebnis sowie eine konkrete Verbesserung. Führe nicht selbst ausgeführte Schritte als ausstehend.

| Schritt | Erwartet | Beobachtet und Beleg | Offen / Frage |
|---|---|---|---|
| 1 – Serie | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ |
| 2 – Rechenlogik | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ |
| 3 – Integrationstest | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ |
| 4 – Bedienung und Fehler | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ |
| 5 – Handbuch | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ |
| 6 – Eigene Bewertung | _auszufüllen_ | _auszufüllen_ | _auszufüllen_ |

## English: guided steps

1. Find the five intakes for A/B or the four for C/D. Explain the order and which checks must precede the handbook.
2. Find the calculator logic and its unit test. Check `6 + 2` and `1 / 2` yourself.
   - Before starting, check the [computer name](shell-examples.md#host-check). Are you on the host or in the container? Compare the full package path.
   - For each format and language, record where prerequisites appear and where the first launch follows. Can you reach all checks from the contents and the quick start? Stop before launching if the target is missing.
   - Copy each block separately into the named shell. Include dialogue, form and exit code checks. Distinguish the result, error message and numeric exit code. Also compare HTTP status for web requests. Record the error and correction in each case.
3. Run one documented integration test. Record the shell, command, expected result and actual result. See the [Bash and PowerShell 7 examples](shell-examples.md#english) if needed.
4. For A/B compare the command, dialogue and form using the same calculation. Check keyboard focus in the TUI and correct `6 / 0` to `6 / 2`. For C/D check recovery in the browser and over HTTP. If an assistive tool is unavailable, write `not tested` with a reason.
   - **[HTTP-01 (C/D)](shell-examples.md#service-check)**. How do you know your package is already running? When may you start it once? What do you do if the address is in use? Which service may you stop?
   - **Keyboard exercise (A–D)** · Does the title tell you the goal? Before typing, explain where to start, how to spot focus and which keys to press in order, repeatedly or together. Try the steps from the PDF and QuickStart in the program. Record differences in focus, result, correction and return.
   - **TUI-01 (A/B)**. Find the keys for moving between fields, choosing an operation, calculating, resetting and exiting in the form. What happens when you press them? Can you read the hints in a narrow window and during an error?
5. Find the text-first handbook source and PDF. Check that they describe the same product revision and place German before English.
   - **[PS-01](shell-examples.md#ps-01) (A–D)**. Open PowerShell 7. Use `Get-Command` to check the commands in the quick start and PDF. Does each command show `Cmdlet` under `CommandType`? Try the steps in the package.
   - **PDF-01 (A–D)**. Switch languages at the top. Open a chapter from the contents on page 1 and return using the keyboard. Follow the exercise using only the handbook. Before each step, show what you expect to happen. Can you correct the error and exit on your own? Record the page, interface and any missing hint.
   - **[Practice](../../programming-handbooks.md#english)**. Find the practice copy from the quick start. Predict the result, change the code and run it again. What values does the debugger show? Compare printed values with the answers at the end. Restore the original state. Record system, editor and pending steps.
   - **Getting started and going further** · Can you find the language folder and protect existing work without prior knowledge? Where do you set the inputs before launch? Show the stops in VS Code and the terminal separately. Change one value, explain the diagnostic and result and remove the diagnostic. Identify the first unclear step. Distinguish your own checks, tests by apprentices and pending routes.
   - **Debugger warning** · Can you find the explanation before the next command? Point out what to enter and what to read. Which stop reason and location confirm a hit? What do you do if the program keeps running, you interrupt it yourself or it has already exited?

6. Record one question, one difference or `no difference observed`. State exactly what you reviewed yourself. If an instruction fails or is hard to find, note its location, the step, the result and one concrete improvement. Mark steps you did not perform as pending.

Use the six rows above for the English review as well; do not copy CI success into the observed-result column without doing the step.

**Übergabe / Handoff:** Übernimm konkrete Rückmeldungen als menschliche Beobachtung in den [Laufbericht](run-report-template.md#deutsch-verbesserungen-für-den-nächsten-lauf). Eine ausstehende Lernprüfung ist kein negativer Produkttest und keine Freigabe zur Bereinigung. / Carry concrete feedback into the [run report](run-report-template.md#english-improvements-for-the-next-run) as human observation. Pending learner review is neither a product test failure nor cleanup approval.
