# Vorlage 4: Web-Handbuch / Template 4: Web handbook

**Status:** Inaktive Vorlage. Erst nach belegtem Abschluss der Weboberfläche instanziieren und prüfen.

**EN status:** Inactive template. Instantiate and review it only after the web UI has a proven completion.

## Deutsch

**Auftrag:** Schreibe eine versionierte, textorientierte Anleitung für lokalen Start, HTTP-Vertrag, Weboberfläche, Fehler, Tests und Tastaturbedienung. Erzeuge daraus ein PDF-Handbuch. Der vollständige deutsche Teil steht vor dem gleichwertigen englischen Teil; beide sind ungefähr CEFR B2 und erklären Fachbegriffe beim ersten Auftreten.

**Start aus dem Abnahmepaket:** Zeige auf der ersten Seite jeder Sprache zuerst PowerShell 7 (`pwsh`), auf macOS und Linux danach Bash als eigene Alternative. Gib den konkreten Ordnerwechsel vom Benutzerordner, die Pfad- und Dateiprüfung, Start, Beispiel mit Sollwert und Beenden an. Rufe Startdateien als Ganzes auf. Trenne Entwicklerbefehle vom Einstieg. Prüfe die aus dem fertigen PDF kopierten Befehle mit dem tatsächlich übergebenen Paket in jeder gezeigten Shell.

Zeige im API-Abschnitt zuerst einen vollständigen PowerShell-7-Aufruf und danach gleichwertige Aufrufe mit curl in Bash. Beschreibe das zweite Terminal, den benötigten Ordner und die Übernahme des aktuellen lokalen Ports aus der Startmeldung. Prüfe Erfolg, Eingabefehler und Korrektur mit denselben Daten. Zeige in jeder Shell HTTP-Status und Antwortinhalt und prüfe beides mit den aus dem fertigen PDF kopierten Befehlen.

**Abnahme:** Quelltext und PDF beschreiben denselben geprüften Stand. Prüfe im PDF Struktur, Dokumentsprache, Überschriften, Lesereihenfolge, Links und Textalternativen. Dokumentiere automatische und praktische A11Y-Prüfungen getrennt, einschließlich nicht geprüfter Kriterien. Gib keine pauschale WCAG-2.2-AA-Konformität ohne entsprechenden Nachweis an.

**Abhängigkeit:** Bindend nach Web-Vorlage 3; Abschluss der Serie.

## English

**Request:** Write a versioned text-first guide for local startup, HTTP contract, web UI, errors, tests and keyboard use. Generate a PDF handbook from it. Complete German comes before equivalent English; both target about CEFR B2 and explain terms on first use.

**Start from the acceptance package:** On the first page of each language, show PowerShell 7 (`pwsh`) first and a separate Bash alternative on macOS and Linux. Give the exact folder change from the home folder, path and file checks, launch, example with expected output and exit. Run launcher files as a whole. Separate developer commands from startup. Test commands copied from the final PDF against the actual delivery package in every documented shell.

In the API section, show a complete PowerShell 7 example first, then equivalent curl commands in Bash. Explain the second terminal, working folder and how to use the current local port from the startup message. Cover success, invalid input and correction with the same data. Display and verify HTTP status and body in both shells using commands copied from the final PDF.

**Acceptance:** Source and PDF describe the same tested revision. Check PDF structure, language, headings, reading order, links and text alternatives. Record automated and practical accessibility reviews separately, including untested criteria. Do not claim overall WCAG 2.2 AA conformance without supporting evidence.

**Dependency:** Binding after web template 3; closes the series.
