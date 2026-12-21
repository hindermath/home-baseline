# SB-03 · Eine Netzgrenze erklären / Explain a network boundary

<div lang="de">

## Deutsch

**IT-System-Elektronik · etwa 25 Minuten**. Löse zuerst [Aufgabe 01](../SB-01/README.md).

**Ziel und Einstieg.** Eine Netzgrenze erklären. Folge der [Startanleitung](../../README.md). Nutze nur erfundene Daten in einer eigenen Übungskopie.

1. Notiere deine Vermutung. Ein Container ist eine abgetrennte Umgebung für ein Programm. Prüfe im Projektordner zuerst die Vorbereitung mit `pwsh -NoProfile -File ./Test-Sandbox.ps1 -CheckOnly`. Für den vollständigen Versuch nutze den freigegebenen Übungsrechner gemäß Startanleitung.
2. Lies in `probe.go`, der Programmdatei, die Prüfung von `/proc/net/dev`. Diese Systemdatei listet Netzanschlüsse des laufenden Systems auf. Vergleiche die Prüfung mit der Ausgabe ohne `-CheckOnly`. Musst du ein Kabel vom Übungsrechner abziehen? Begründe deine Antwort ohne Umbau.
3. Halte Eingabe, Beobachtung und Entscheidung als Text fest. Begründe Abweichungen von deiner Vermutung.

**Selbstkontrolle.** Du trennst den Netzanschluss des Rechners von der Sicht im Container.

</div>

<div lang="en">

## English

**IT systems electronics technicians · about 25 minutes**. First complete [task 01](../SB-01/README.md).

**Goal and setup.** Explain a network boundary. Follow the [getting started guide](../../README.md). Use only fictional data in your own practice copy.

1. Write down your prediction. A container is an isolated environment for a program. In the project folder check the setup first with `pwsh -NoProfile -File ./Test-Sandbox.ps1 -CheckOnly`. For the full test use the approved practice computer as described in the guide.
2. Read the check for `/proc/net/dev` in the program file `probe.go`. This system file lists network interfaces. Compare the check with the output obtained without `-CheckOnly`. Must you unplug the practice computer? Explain without changing the setup.
3. Record your input, observation and decision as text. Explain any differences from your prediction.

**Self-check.** You distinguish the computer’s connection from the container’s view.

</div>
