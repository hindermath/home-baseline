# Merkliste für die Preset-Auswertung / Preset review candidates

## Deutsch

**Offen für die Auswertung nach B2.** Die acht Prüffragen stammen aus der
Quellensichtung. Die Vorschläge berücksichtigen auch Beobachtungen aus B2.
Eine Entscheidung über neue Preset-Regeln steht aus.
Vergleiche jede Idee zuerst mit der dann installierten Version. Halte im
[Rückblick](run-report-template.md) vorhandene Abdeckung, Lücke und Gegenprobe
fest. Übernimm nur projektübergreifende Regeln in ein Preset. Konkrete
Frameworks, Tastensequenzen und Rechnerbeispiele bleiben im [Runbook](README.md).

| Preset | Prüffrage und Gegenprobe |
|---|---|
| Autonomous Run | Muss eine geänderte Referenzausgabe fachlich erklärt werden? Ersetze in einer Testkopie den Sollwert ohne Begründung und prüfe die Reaktion. |
| A11Y | Trennt der Nachweis semantische Lesereihenfolge, tatsächliche Bedienung und Hilfsmittel? Prüfe den Fall einer korrekten Textfolge bei falschem Fokus. |
| Secure Development Assurance | Verlangen unterdrückte Fehler und Ausnahmen von Sicherheitsregeln eine prüfbare Begründung? Vergleiche je einen begründeten und unbegründeten Fall. |
| Constitution | Lässt sich eine technisch erzwungene Regel bis zu ihrem Zweck und ihrer Prüfung zurückverfolgen? Suche eine Prüfung ohne zugeordnete Regel. |
| Agent Parity | Können mehrere Agenten eine gemeinsame Quelle verwenden? Prüfe auch abweichende Kopien und auf Plattformen ohne symbolische Links erzeugte Dateien. |
| Architecture | Fallen nach einer Architekturänderung überholte Annahmen in Tests und Dokumentation auf? Behalte probeweise eine widersprechende alte Prüfung bei. |
| Cross-Platform | Führt ein plattformspezifischer Fehler zu einem passenden Regressionstest? Prüfe, wie ein fehlender nativer Lauf dokumentiert wird. |
| Project Statistics | Werden Ausführungsumgebung und Prüfart getrennt gezählt? Vergleiche Simulation, nativen Lauf und Wiederholung desselben Tests. |

### Vorschläge für die gemeinsame Auswertung von B2

**Erst nach Thorstens persönlicher Gesamtabnahme von B2 und vor jeder Bereinigung**
die Vorschläge anhand der noch verfügbaren Pakete, Arbeitsstände und
Prüfprotokolle auswerten. Dazu die acht Prüffragen oben nutzen. Im
[Gesamtbericht](run-report-template.md) je ID den vorhandenen Stand, Beleg oder
Prüflücke, Nutzen, Aufwand, Risiko und die Empfehlung festhalten. Doppelte
Befunde zusammenführen. Abnahmerelevante Fehler von späteren Verbesserungen
trennen und die Entscheidungen mit Thorsten abstimmen. Umsetzung und
[Bereinigung](acceptance.md) brauchen jeweils einen eigenen Auftrag.

| ID | Priorität | Bereich und Gegenprobe |
|---|---|---|
| B2-01 | Hoch | **Architecture und Secure Development Assurance.** Verfolge eine Regel von der Begründung im Entscheidungsprotokoll (ADR) über die ausführbare Prüfung bis zur unabhängigen Gegenprobe. Prüfe bei Ablösung, welche Ausnahmen und Tests entfallen. Bestehende Nachweise verknüpfen und ihre Historie bewahren. |
| B2-02 | Hoch | **Level 0 und Runbook A/B.** Vergleiche Eingabe, Fokus, Größenwechsel und Fehlerkorrektur über alle sechs Sprachpfade. Prüfe, ob ein gemeinsamer Interaktionsvertrag mit je einem Framework-Adapter genügt. Vergleiche erwartete und beobachtete Bildschirminhalte je Schritt, ohne identische Gestaltung zu verlangen. |
| B2-03 | Mittel | **A11Y und Runbook A–D.** Verknüpfe über dieselbe Fall-ID die semantische Prüfung mit den getrennten Beobachtungen zu Tastatur, Screenreader und Braille. Fehlende Prüfungen bleiben offen. Automatische Ergebnisse allein belegen keine Konformität. Swift 005 zeigt, warum wir sichtbare Seitenränder und die Textauswahl auf der Titelseite getrennt prüfen. Die Auswahl mit PDFKit sowie Praxistests mit VoiceOver und Braille bleiben offen. |
| B2-04 | Mittel | **Cross-Platform und CI/CD.** Trenne Testergebnis und Herkunft. Zähle ausgeführte, übersprungene und wiederverwendete Prüfungen getrennt. Prüfe, ob ein Paket pro exakter Build-Konfiguration genügt. Vor Wiederverwendung Quellstand, Plattform, Architektur, Toolchain, Abhängigkeiten, Optionen und Paketprüfsumme abgleichen. Pflichtprüfungen bleiben verbindlich. Kennzeichne Ersatzprüfungen mit Fall-ID, Grund und verbleibender Lücke. Bei Swift waren 112 von 120 Fällen direkt und acht über die Befehlszeile abgedeckt. Prüfe, welche Anforderungen an die Oberfläche dabei offenbleiben. |
| B2-05 | Niedrig | **Agent Parity.** Prüfe zuerst, ob unabhängiger Sollbestand und Paritätsprüfung eine veraltete Kopie erkennen. Gemeinsame Quellen beobachten und Windows-Portabilität beachten. Keine Umstellung auf symbolische Links vorgesehen. |
| B2-06 | Niedrig | **Level 0 und Programmierhandbücher.** Prüfe anhand einer passenden Übung, ob Lernende das Ergebnis vorhersagen, eine Änderung durchführen und das Ergebnis selbst nachprüfen können. Den [bestehenden Lernteil](../../programming-handbooks.md) nutzen und nur bei einer belegten Lücke ergänzen. Teste die Anleitung in frischen Übungskopien. Prüfe ab dem ersten Ausbildungsjahr jeden Schritt mit Ziel, Eingabe, Sollwert und Fehlerhilfe. Verlinke die Vertiefung für erfahrene Entwicklerinnen und Entwickler (B2-41 bis B2-44). Prüfe im Debugger Start, Halt, Variablen, Fortsetzung und Ergebnis einzeln. Bei Swift 005 gelang die Nachprüfung mit LLDB in vier Kopien. Die Warnung zur Auswertung von Ausdrücken bleibt dokumentiert. |
| B2-07 | Hoch | **Autonomous Run Governance und Parallel Autonomous Run Governance.** Prüfe, wie sich eine erneut ausgestellte Übergabe auf abhängige Nachweise auswirkt. Siehe Gegenprobe unten. |
| B2-08 | Hoch | **Autonomous Run und Cross-Platform.** Bei Rust 003 fehlte das ursprüngliche Build-Artefakt für den Bytevergleich. Prüfe vor der Übergabe, welche Dateien der Folgeschritt braucht. Stelle sie mit Herkunft und Prüfsummen in einer leeren Arbeitskopie wieder her. Fehlt das Original, muss die Prüfung das vor dem Build melden. Ein neuer Build belegt keine Identität mit dem Original. |
| B2-09 | Hoch | **Secure Development Assurance und Security Scan.** Bei C# 004 meldete die Prüfung eine fehlende .NET-Lockdatei, bei Java 004 scheiterte die Compilerprüfung. Prüfe Abhängigkeiten und Compileroptionen früh im tatsächlichen Prüfverzeichnis. Vergleiche vollständige und unvollständige Pakete. Kann die Diagnose einen Paketierungsfehler von einem Produktfehler unterscheiden? |
| B2-10 | Hoch | **Autonomous Run und Parallel Autonomous Run.** Bei Swift 002 enthielt der gemeldete Dokumentationspfad ein unerwartetes Anführungszeichen. Vergleiche die erwarteten Pfade mit den erkannten. Prüfe Dateien mit Leerzeichen, zitierte Markdown-Verweise, Verzeichnisse und fehlende Ziele. Gültige Verweise müssen auflösbar bleiben, fehlende oder unzulässige Ziele die Übergabe sperren. Zum Prüfumfang siehe B2-27. |
| B2-11 | Hoch | **Autonomous Run und A11Y.** Bei Go 004 fehlten trotz vollständiger Aufgabenliste die Zifferngrenze und die Korrekturhilfe. Prüfe, ob die Validierung einen reproduzierbaren Fehler an die freigegebene Implementierungsphase zurückgibt. Bewahre den Fehlversuch auf. Wiederhole nach der Korrektur den konkreten Fall und die betroffenen Prüfungen. Stoppe bei fehlender Befugnis oder erreichtem Wiederholungslimit. |
| B2-12 | Hoch | **Autonomous Run und Parallel Autonomous Run · Stopp.** Prüfe den Stopp vor jeder neuen Phase, Modellvorprüfung, Wiederholung und Übergabe, auch in getrennten Warteschlangen. Ein laufender Schritt darf seinen sicheren Haltepunkt erreichen. Prüfe, ob ein zweiter Stopp folgenlos bleibt und abgeschlossene Arbeit erhalten bleibt. |
| B2-13 | Hoch | **Parallel Autonomous Run · Zustandsabgleich.** Vergleiche pro Serie den letzten Versuch, den lokalen Arbeitsstand, laufende Prozesse und die Warteschlange. Trenne angeforderten Stopp, bestätigten Halt und fachlichen Fehler. Ein beendeter Prozess ohne Ergebnis bleibt ungeklärt. Prüfe einen gleichzeitigen Fehler und Halt sowie einen veralteten Eintrag „läuft“. |
| B2-14 | Hoch | **Parallel Autonomous Run · Zuverlässige Statusdateien.** Teste in einer Kopie einen atomaren Dateiaustausch und kurzzeitige Lesefehler. Wiederhole nur den Lesezugriff begrenzt. Bei dauerhaft fehlendem, beschädigtem oder widersprüchlichem Stand keinen Start erlauben. Prüfe Besitzer und Gültigkeit der Sperre vor jeder Einplanung. |
| B2-15 | Hoch | **Autonomous Run und Agent Parity · Dokumentationsstände.** Prüfe jede historische Fassung gegen ihren archivierten Versuch, die aktuelle Fassung gegen den gesamten aktuellen Umfang. Unterscheide historische Verweise von aktiven Sollwerten in Spezifikation und Plan. Teste eine zulässige Ergänzung und einen echten Widerspruch. Erst nach gültiger Dokumentationsprüfung von Validate zu Retrospective wechseln. Zur Unabhängigkeit der Nachweise siehe B2-28. |
| B2-16 | Hoch | **Cross-Platform, Model Routing und Security Scan · Umgebung und Gültigkeit.** Vergleiche vor dem Wiedereinstieg Profil, installierte Versionen, Modellzugriff je Rolle, Dienste, Laufzeitpfade und verfügbare Offline-Pakete im tatsächlichen Arbeitsordner. Prüfe geänderte Werkzeuge und abgelaufene Quittungen auch nach Wartezeit. Erneuere betroffene unabhängige Bestätigungen vor Verwendung. |
| B2-17 | Hoch | **Autonomous Run · Wiederholung ab dem ersten unbelegten Schritt.** Prüfe die Pfade ohne Schreibzugriff. Protokolliere vor dem ersten Werkzeugaufruf die Absicht mit eindeutiger Versuchs- und Aufrufkennung, danach die Wirkung. Teste doppelten Aufruf, fehlenden Vorabeintrag und Exitcode 0 mit blockiertem Ergebnis. Unbekannte Nebenwirkungen zuerst klären. |
| B2-18 | Mittel | **Project Statistics · Wiederaufnahme ohne Doppelzählung.** Vergleiche die saubere Ausgangsbasis mit dem unveränderten Arbeitsstand. Weise unversionierte Dateien separat aus. Zähle wiederverwendete Phasen, neue Versuche, Gegenproben und manuelle Eingriffe getrennt. Prüfe, dass eine erneute Messung weder Arbeitsänderungen überschreibt noch eine zweite Übergabe zählt. |
| B2-19 | Hoch | **Autonomous Run Governance und Parallel Autonomous Run Governance · Plattformübergreifende Statusberichte.** Übernimm das B2-Berichtsformat in beide Statusbefehle. Vergleiche die Berichte für denselben Teststand unter macOS, Windows und Linux/Ubuntu ohne persönliche Agentenvorgaben. |
| B2-20 | Hoch | **Autonomous Run und Parallel Autonomous Run · Hängende Testprozesse.** Prüfe gezielt den zuvor fehlgeschlagenen Bereinigungspfad. Die Übergabe bleibt offen, bis das fristgerechte Beenden der eigenen Testprozesse belegt ist. |
| B2-21 | Hoch | **Autonomous Run und Parallel Autonomous Run · Wiederholte Unterbrechungen.** Prüfe, ob die Steuerung nach mehreren Fehlversuchen und Halten den letzten gültigen Stand jeder Serie erkennt, auch wenn sich die Übergabe aus dem vorigen Schritt geändert hat. |
| B2-22 | Hoch | **Security Scan, Autonomous Run und Parallel Autonomous Run · Prüfbestätigungen nach Bedarf erneuern.** Plane unabhängige Nachprüfungen vor technischen Übergaben. Sichere den Abschluss und prüfe vor technischer Wiederverwendung erneut. |
| B2-23 | Hoch | **Parallel Autonomous Run · Freigabe und tatsächlicher Start.** Kläre, welche Serie nach einer Freigabe noch auf einen Platz wartet, auch wenn sie lokal noch als pausiert gilt. |
| B2-24 | Hoch | **Autonomous Run und Project Statistics · Aufgabe erneut öffnen.** Prüfe, ob Aufgabenliste, Prüfphase und Statistik nach einer fehlgeschlagenen Prüfung zusammenpassen, auch bei einem weiteren Halt. |
| B2-25 | Hoch | **Security Scan, Autonomous Run und Parallel Autonomous Run · Erneuerte Bestätigung verwenden.** Prüfe am Folgeschritt, welche Bestätigung tatsächlich verwendet wurde. |
| B2-26 | Hoch | **Cross-Platform, Secure Development Assurance, Security Scan und Autonomous Run (seriell und parallel) · Vollständige Paketvorbereitung.** Prüfe vor dem Start die benötigten Pakete für alle geplanten Schritte in der jeweiligen Arbeitsumgebung. Belege die Offline-Nutzung auch für spätere Features. |
| B2-27 | Hoch | **Autonomous Run und Parallel Autonomous Run · Sichtbarkeit von Linkzielen.** Ergänze B2-10 um die Frage, ob das Ziel in der Quellkopie oder erst im ausgelieferten Paket verfügbar ist. |
| B2-28 | Hoch | **Autonomous Run und Parallel Autonomous Run · Unabhängige Nachweise.** Ergänze B2-15 um die Prüfung, ob eine Verweiskette zum eigenen Nachweis oder zum zugehörigen Laufzustand zurückführt. |
| B2-29 | Hoch | **Autonomous Run und Cross-Platform · Programmoptionen.** Prüfe, welche Optionen beim tatsächlichen Start wirksam waren. Unterscheide zulässige Reihenfolgen von einer bloßen Erwähnung im Text. |
| B2-30 | Hoch | **Parallel Autonomous Run · Zustandsdateien.** Prüfe, ob die Warteschlange einen kurzzeitig fehlenden Stand sicher erneut liest und jede berechtigte Serie höchstens einmal startet. |
| B2-31 | Hoch | **Autonomous Run und Cross-Platform · Programmstand.** Prüfe, ob das gestartete und das ausgelieferte Programm mit der geprüften Bauausgabe übereinstimmen. |
| B2-32 | Hoch | **Autonomous Run und Parallel Autonomous Run · Bestehende Verweisfehler.** Vergleiche den Ausgangsstand mit dem aktuellen Stand. Prüfe bei jedem Fehler, ob er die Übergabe betrifft. |
| B2-33 | Hoch | **Autonomous Run und Parallel Autonomous Run · Fortschritt während der Implementierung.** Vergleiche die Aufgabenliste mit dem gespeicherten Zähler desselben Versuchs. Zeige Abweichungen in beiden Statusberichten. |
| B2-34 | Hoch | **Project Statistics Governance, Autonomous Run Governance und Parallel Autonomous Run Governance · Laufzeit und Autonomie.** Belege Dauer, Wartezeiten, Auslastung und Eingriffe. Kennzeichne den Vergleich mit einem seriellen Lauf als Modellrechnung. |
| B2-35 | Hoch | **Autonomous Run und Parallel Autonomous Run · Abschluss nach Nachprüfung.** Verknüpfe den früheren Fehlversuch mit dem bestätigten Endstand je Feature. |
| B2-36 | Hoch | **Cross-Platform und Autonomous Run · Terminalausgaben.** Prüfe Darstellung, unveränderte Ausgabedaten und Rückkehr zur Shell getrennt. |
| B2-37 | Hoch | **Security Scan und Secure Development Assurance · Treffer in Laufzeitdateien.** Prüfe jeden Fund gegen die vertrauenswürdige Originalfassung. |
| B2-38 | Hoch | **Cross-Platform, Security Scan und Autonomous Run (seriell und parallel) · Paketpfad der Nachprüfung.** Prüfe, welchen Offline-Bestand der unabhängige Prüfprozess tatsächlich nutzt. |
| B2-39 | Hoch | **Security Scan und Secure Development Assurance · Aussagekraft der Stückliste.** Kläre leere Binärscans und binde ergänzende Nachweise an die konkreten Programmdateien. |
| B2-40 | Hoch | **Autonomous Run, Parallel Autonomous Run und Cross-Platform · Handbuchstart.** Prüfe PDF und QuickStart einzeln aus dem echten Benutzerordner und einem fremden Ordner. Fehlt das Ziel, darf kein Programm starten. |
| B2-41 | Hoch | **Level 0 · Sprachordner.** Ergänze B2-06 und B2-40. `Probe` war bereits belegt. Verwende je Sprache einen eigenen Namen wie `Probe_CSharp`. Prüfe bei erneutem Kopieren den Abbruch ohne Überschreiben. |
| B2-42 | Hoch | **Programmierhandbücher · Startwerte in VS Code.** In C# fehlte der Weg zu den drei Argumenten vor F5. Zeige Datei, Ordner, Auswahl und Eingaben einzeln. Prüfe einen gemeinsamen statt drei getrennter Werte als Fehlerfall. Eine geprüfte Konfiguration belegt noch keinen Halt im Editor. |
| B2-43 | Hoch | **Cross-Platform · Debugger im Terminal.** In C# fehlte der LLDB-Weg. Prüfe Argumente, Halt, Aufrufliste, Fortsetzung, Ergebnis und Rückkehr. Der Halt am nativen .NET-Einstieg auf dem Mac ist unabhängig vom C#-Haltepunkt im Editor. Prüfe mit der konkreten Build-Option und dem tatsächlichen Quellstand, ob am Halt bereits ein Wert sichtbar ist. Unterscheide Startargumente und lokale Variablen. |
| B2-44 | Hoch | **Level 0 · Aussagekräftige Diagnose.** Die feste Marke `Probe / Check` zeigte keine Werte. Erkläre Zweck und Einfügestelle. Vergleiche Diagnose und Ergebnis mit zwei synthetischen Eingaben und prüfe nach Entfernen und Neubau den Ausgangsstand. |
| B2-45 | Hoch | **Level 0 · Prüfweg vor dem Start.** In C# folgte der Prüfweg erst nach den Selbsttests. Prüfe je Sprache in PDF, QuickStart und Web den Weg von der Sprachwahl über Voraussetzungen, Sollwerte und Abbruch bis zum ersten Aufruf. Auch `--help` startet das Programm. Verschiebe in einer Testkopie eine Pflichtprüfung hinter den Aufruf. Die Lernprüfung muss dies erkennen. |
| B2-46 | Hoch | **Level 0 · Ein Befehlsblock je Shell.** Bei Rückgabecode, Dialog und Formular standen PowerShell und Bash zusammen. Kopiere in jeder Ausgabe jeden beschrifteten Block einzeln in die passende Shell. Prüfe auch Folgeseiten. Halte die Eingaben im Programm getrennt. Erkenne als Gegenprobe eine Bash-Zeile im PowerShell-Block. |
| B2-47 | Hoch | **Level 0 · Rückgabecode erklären.** Ein unkommentierter Zahlenwert nach einem Fehler wirkte wie ein Ergebnis. Vergleiche bei Fehler und Korrektur Ergebnis, Fehlermeldung und Programmstatus getrennt. Prüfe nach [PS-01](shell-examples.md#ps-01) den Zahlenwert des Prozesses und in Bash die unmittelbare Abfrage. Erkenne eine zwischenzeitlich überschriebene Rückgabe. |
| B2-48 | Hoch | **Level 0 · Tastaturübungen nach Lernziel benennen.** „Die 28 Tasten“ zählte Eingaben einschließlich Wiederholungen und Tastenkombinationen. Benenne die Aufgabe. Erkläre vor der ersten Folge den Ausgangszustand, die sichtbaren Feldnamen, den Fokus und die Tasten. Prüfe an PDF und QuickStart, ob sich einzelne Schritte, Wiederholungen und gleichzeitig gedrückte Tasten eindeutig unterscheiden lassen. Spiele die Folge am Paket bis zur Fehlerkorrektur und zum Beenden nach. |
| B2-49 | Hoch | **Level 0 · Warnungen beim Debuggen einordnen.** Ergänze B2-43. Bei C# meldete LLDB vor dem Start `no locations (pending)`. Nach `run` war zunächst nur `launched` sichtbar. Zeige die Warnung beim auslösenden Befehl, getrennt von Eingaben. Prüfe den Haltegrund und die Zielfunktion. Vergleiche mit einem manuellen Halt und einem Lauf ohne Treffer. Dokumentiere den sicheren nächsten Schritt je Zustand. Die persönliche Nachprüfung von C# gelang in VS Code und anschließend mit LLDB. Die Ursache des früheren Stillstands bleibt ungeklärt. |

#### B2-07 · Wiederaufnahme nach erneuerter Übergabe

In B2 bezogen sich die Nachweise für Schritt 002 nach der erneuten Übergabe
von 001 noch auf den alten Stand. Bei C# betraf das die geprüften Änderungen
(AEI109), bei Go die Prüfsumme in Spezifikation und Plan (AEI104).

- **Autonomous Run Governance.** Prüfe in einer Testkopie zuerst eine unveränderte
  Übergabe, dann eine mit neuen Metadaten und schließlich eine mit geändertem
  Inhalt. Welche Nachweise hängen jeweils davon ab? Bewahre die alte Fassung
  mit ihrer Prüfgrundlage. Prüfe jede betroffene Aussage am neuen Stand erneut.
  Das Ersetzen der Prüfsumme allein genügt nicht.
- **Parallel Autonomous Run Governance.** Prüfe mit zwei betroffenen und einer
  unabhängigen Serie, ob die unabhängige Arbeit weiterläuft. Kann jede betroffene
  Serie nach bestandener Nachprüfung bei freiem Platz genau einmal fortfahren?
  Bei gesetztem Stopp oder fehlender Bestätigung darf sie nicht starten.
  Miss ab der Startberechtigung, wie lange ein freier Platz ungenutzt bleibt.
  Erfasse Sperrgrund, Start und bestätigte Übergabe je Serie. Vergleiche die
  getrennten lokalen Koordinatoren aus B2 mit einem einzelnen unveränderten
  Koordinator. Prüfe jeweils die automatische Nachbesetzung und die Einhaltung
  des gemeinsamen Parallelitätslimits.

#### B2-19 · Statusberichte für serielle und parallele Läufe

- `speckit.autonomous-status` zeigt je Feature eine Zeile in Reihenfolge.
  `speckit.parallel-autonomous-status` zeigt je Serie, Projekt oder Sprache
  eine Zeile und je Feature eine Spalte. Ergänze belegte und maximale Plätze,
  Warteschlange und Nachrückreihenfolge.
- Beginne mit Kurzfazit, Datum, Uhrzeit und Zeitzone. Zeige je Feature Phase,
  erledigte und gesamte Aufgaben sowie den Status mit Textlegende. Trenne
  Aufgabenabschluss, Vorprüfung, bestätigte Übergabe und persönliche Abnahme.
- Zeige nach der Übersicht für jedes aktive oder blockierte Feature eine
  Detailansicht. Liste die Phasen mit Status und Zeitpunkt des letzten
  Wechsels auf. Nenne erledigte und offene Aufgaben, die wichtigsten
  Prüfergebnisse, noch fehlende Bestätigungen und den nächsten Schritt.
  Verlinke die Belege. Zeige den Verlauf der beiden Aufgabenzähler aus
  B2-33 mit Zeitangaben. Ein eigener Balken mit Anzahl und Prozent zeigt
  den Aufgabenfortschritt. Die Gesamtquote zählt nur bestätigte Übergaben.
- Nenne je Blocker Ursache, Korrektur, Gegenprobe und offene Bestätigung.
  Zeige aktuelle und nächste Arbeit. Unterscheide Stoppwunsch, tatsächlichen
  Halt und Wiederaufnahme.
- Vergleiche bestätigte Features, Gesamtzahl, Prozent und Anzahl je Status
  mit dem letzten Bericht. Zähle jedes Feature einmal. Verlinke Nachweise
  und kennzeichne fehlende, veraltete oder widersprüchliche Daten.
- Prüfe beide Befehle rein lesend mit einem Wiederholungsversuch und einer
  vollständigen Aufgabenliste ohne Übergabebestätigung. Die Zahl bestätigter
  Features darf in beiden Fällen nicht steigen. Vergleiche Status und Zahlen
  über alle Plattformen hinweg. Weise fehlende native Prüfungen separat aus.

- Nutze die [Berichtsvorlage](run-report-template.md#status-de) mit Balken und gleichwertigem Text für alle vier IT-Berufe.

#### B2-20 · Prozessbereinigung nach einem Testfehler

Bei Go 004 (T006) wartete die Bereinigung nach dem Dekodierfehler
`short escape` trotz einer Frist von 15 Sekunden bis zum globalen Timeout
nach rund 600 Sekunden. Die Wiederholung bestätigte die Ablehnung der
Testauswahl. Sie durchlief den fehlerhaften Bereinigungspfad nicht.

- Stelle den Fehler in einer isolierten Gegenprobe mit einem absichtlich
  hängenden Testkind nach. Belege, dass der betroffene Bereinigungspfad
  erreicht wurde. Bewahre den ersten Fehlversuch und die Gegenprobe getrennt auf.
- Prüfe das Ende des eigenen Testprozesses und seiner Kindprozesse innerhalb
  der für den Test festgelegten Frist. Protokolliere Frist, gemessene Dauer,
  Endzustand und verbliebene Prozesse. Ein unabhängiger Kontrollprozess
  muss unbeeinträchtigt bleiben.
- Fehlt der Nachweis oder läuft die Frist ab, bleibt die Übergabe blockiert.
  Ein erfolgreicher anderer Testlauf allein schließt den Befund nicht.

#### B2-21 · Wiederaufnahme nach mehreren Fehlversuchen und Halten

Beim zweiten Wiederanlauf in B2 erwarteten lokale Startskripte noch den
ersten Versuch und einen unveränderten Vorgängerstand. Prüfe getrennt,
welche Lücke im Skript und welche im installierten Preset liegt.

- **Seriell.** Lass in einer Testkopie zwei Versuche scheitern. Halte an,
  gib die Fortsetzung frei, erneuere die Übergabe des Vorgängers und halte
  erneut an. Bewahre die Versuche mit ihren Kennungen und Nachweisen auf.
- **Nach der zweiten Freigabe.** Gleiche den tatsächlichen Arbeitsstand mit
  der zuletzt gültigen Übergabe ab. Prüfe Abhängigkeiten, Prüfsummen und
  Ablaufzeiten. Bestätige geänderte oder abgelaufene Nachweise erneut.
  Setze beim ersten noch unbelegten Schritt an. Ist die Reihenfolge unklar,
  sperre die betroffene Serie und benenne den fehlenden Beleg.
- **Parallel.** Ergänze eine wartende und eine abgeschlossene Serie. Spiele
  einen veralteten Status und eine doppelte Freigabe ein. Prüfe, dass die
  abgeschlossene Serie ruht, die Warteschlange erhalten bleibt und jede
  berechtigte Serie bei freiem Platz genau einmal startet. Ein neuer Stopp
  hat Vorrang. Belege Start und Übergabe je Versuch getrennt (B2-07, B2-12
  bis B2-18).

#### B2-22 · Prüfbestätigungen nach Bedarf erneuern

In B2 lagen die Fristen für zehn der 19 bestätigten Übergaben nur 27 Sekunden
auseinander. Prüfe in einer Testkopie, ob die Steuerung auch während eines
Laufs rechtzeitig reagiert. Ergänze damit die Prüfung beim Wiederanlauf
(B2-16) und den Umgang mit geänderten Übergaben (B2-07).

- **Planen.** Erfasse je Schritt die geprüfte Fassung, die Vorgänger und die
  Ablaufzeit mit Zeitzone. Ermittle für die nächste technische Übergabe
  die früheste Frist der benötigten Nachweiskette. Reicht die Gültigkeit
  samt Zeitpuffer nicht aus, plane die unabhängige Nachprüfung automatisch
  im freigegebenen Umfang ein. Rechne vom früheren der beiden Termine
  zurück, dem nächsten Einsatz oder dem Ablauf.
  Berücksichtige Wartezeit, Prüfdauer, freie Plätze und einen Zeitpuffer.
  Aktualisiere den Plan nach jeder Übergabe und nach einer Pause.
- **Prüfen.** Lass die Quellen und betroffenen Abhängigkeiten unabhängig
  prüfen. Bewahre alte und neue Bestätigung getrennt auf. Eine Änderung
  des Datums genügt nicht. Prüfe vor jeder Nutzung erneut, ob die Bestätigung
  noch gilt und zur aktuellen Fassung passt.
- **Gegenprobe.** Lass mehrere Fristen in der Warteschlange und während
  einer Pause verstreichen. Verzögere eine Prüfung und ändere einen Vorgänger.
  Sperre nur abhängige Schritte, solange der gültige Nachweis fehlt.
  Unabhängige Arbeit darf innerhalb des Platzlimits weiterlaufen. Ein Stopp
  hat Vorrang. Nach Freigabe und erfolgreicher Prüfung darf jeder berechtigte
  Schritt genau einmal starten.
- **Berichten.** Zeige die nächste Frist, laufende Nachprüfungen, erneuerte
  Bestätigungen und offene Sperren je Serie (B2-19). Zähle ein bereits
  bestätigtes Feature bei der Erneuerung kein zweites Mal.
- **Nach der letzten technischen Übergabe.** Sichere den damaligen Stand
  dauerhaft mit Fassung, Prüfsummen, Richtlinie, Ergebnissen, Fristen und
  Vorgängern. In B2 lagen die sechs ursprünglichen Fristen am 01.01.2027
  zwischen 15:18:35 und 15:23:53 Uhr MEZ. Ein späterer Ablauf lässt den
  belegten Abschluss bestehen. Persönliche Abnahme, Rückblick und
  Archivierung allein lösen keine regelmäßigen Nachprüfungen aus.
- **Technische Wiederverwendung.** Prüfe vor Wiederaufnahme, weiterer
  Übergabe oder neuer Lieferung die Fassung, die geltende Richtlinie und
  alle benötigten Vorgänger. Bei abgelaufenen oder geänderten Nachweisen
  lasse die betroffenen Schritte in Abhängigkeitsreihenfolge unabhängig
  nachprüfen. Belege die tatsächlich verwendete Kette (B2-25). Berichte
  historischen Abschluss, aktuelle Nutzbarkeit und persönliche Abnahme
  getrennt.
- **Gegenprobe nach Abschluss.** Lass in einer Testkopie die früheste
  Frist verstreichen. Beim Lesen des Berichts und bei der persönlichen
  Abnahme bleiben alle Prüfprozesse inaktiv. Fordere dann eine neue
  technische Nutzung an. Auch wenn der letzte Einzelbericht jünger ist,
  muss der abgelaufene Vorgänger die Nutzung sperren. Prüfe, dass sie
  erst mit gültiger Kette gelingt und die Zahl der Übergaben gleich bleibt.

#### B2-23 · Wer wartet, wer arbeitet?

Nach der Freigabe standen Java und Swift in der Warteschlange. Ihre lokalen
Dateien zeigten noch den früheren Halt. Als Python fertig war, forderte die
Steuerung den freien Platz für Rust an. Das Protokoll unterscheidet den
Auftrag vom ersten tatsächlichen Aufruf.

- Vergleiche je Serie die Kennungen von Halt, Freigabe und Versuch mit der
  aktuellen Warteschlange und der Platzbelegung. Zeige den lokalen Stand
  und den Grund für die Wartezeit getrennt. Ein alter Eintrag „läuft“ ohne
  aktuellen Prozessnachweis belegt keinen aktiven Platz (B2-13, B2-19).
- Prüfe zwei Wechsel. Go wechselte innerhalb derselben Serie von 004 zu
  005. Rust rückte nach dem Ende einer anderen Serie nach. Miss jeweils
  die Zeit bis zur Anforderung und bis zum ersten Aufruf. Prüfe bei einem
  neuen Stopp dazwischen, dass kein weiterer Start erfolgt. Bei unklarer
  Freigabe oder Belegung zuerst klären, wer den Platz nutzen darf (B2-07).

#### B2-24 · Nach einem Fehler gezielt zurückgehen

Bei Go 004 scheiterte die Prüfung trotz 62 abgehakter Aufgaben. Die lokale
Steuerung öffnete T006 erneut, stellte die vorige Statistik wieder her
und behielt die geprüften Vorarbeiten. Nach der Korrektur gelang die Übergabe.

- Unterbrich diesen Wechsel in einer Testkopie zwischen zwei Schreibvorgängen.
  Prüfe beim Wiederanlauf Aufgabenliste, Phase, Arbeitsdateien, Statistik
  und alten Fehlerbericht gegen denselben Versuch. Bei Widersprüchen
  keine Übergabe zulassen. Erhalte unabhängige Änderungen.
- Prüfe den Übergang von 62 auf 61 und zurück auf 62 erledigte Aufgaben.
  Wiederhole den Fehlerfall und die betroffenen Prüfungen. Zähle erst nach
  gültiger Bestätigung eine Übergabe. Belege getrennt, was die lokale
  Steuerung und was das unveränderte Preset leisten (B2-11, B2-18, B2-20).

#### B2-25 · Von der Erneuerung zur nächsten Nutzung

Die lokale Nachprüfung legt neue Bestätigungen getrennt vom ursprünglichen
Ergebnis ab. B2-22 behandelt die rechtzeitige Erneuerung. Prüfe zusätzlich
die tatsächliche Nutzung beim nächsten Start und beim Abschluss.

- Verknüpfe Original, neue Bestätigung, geprüfte Fassung, Versuch und
  Vorgänger über Kennungen und Prüfsummen. Belege, welche Bestätigung der
  Folgeschritt geprüft hat. Zeige „erneuert“ und „verwendet“ getrennt.
- Lass in der Testkopie das Original ablaufen. Prüfe eine vollständige neue
  Kette, eine fehlende Verbindung und eine Bestätigung aus einem anderen
  Versuch. Unterbrich die Erneuerung nach dem ersten Schritt. Nach Freigabe
  gültige Ergebnisse erneut prüfen und nur fehlende Prüfungen nachholen.
  Keine alte und neue Kette vermischen. Bei ungeklärter Zuordnung nur die
  abhängigen Schritte sperren (B2-07, B2-21).

#### B2-26 · Pakete für die gesamte Serie vorbereiten

Bei Rust 004 stoppte T005, obwohl die frühe Formularprobe gelungen war.
Die vollständige Offline-Prüfung scheiterte unter anderem an dem fehlenden
Paket `bumpalo 3.20.4`. Unterscheide den Bedarf für das aktuelle Zielsystem
vom Bestand für alle vereinbarten Plattformen (B2-04, B2-09, B2-16).

- **Vor dem Start.** Erfasse je Feature, Plattform und Prozessorarchitektur
  die direkten Pakete und die Pakete, die sie selbst benötigen. Berücksichtige
  gewählte Optionen und Werkzeuge für Bau, Tests und Dokumentation. Halte
  feste Versionen, zugelassene Quellen, Prüfsummen, Lizenzen und den Stand
  der Sicherheitsprüfung fest. Weise noch unbekannte Abhängigkeiten aus.
- **Offline-Probe.** Stelle die Pakete in einer sauberen Kopie mit denselben
  Rechten und Pfaden wie im Lauf bereit. Verhindere Zugriffe auf das Netz
  und auf private Paketbestände. Prüfe getrennt, ob die vollständige Paketliste
  verfügbar ist und ob sich das jeweilige Ziel damit bauen und testen lässt.
  Kennzeichne fehlende native Prüfungen auf anderen Plattformen.
- **Gegenprobe.** Entferne nur in einer Wegwerfkopie ein indirektes Paket,
  das erst ein späterer Schritt braucht. Die Vorprüfung soll Paket, Version,
  Ziel und ersten betroffenen Schritt nennen. Prüfe auch eine falsche Prüfsumme.
  Ergänze die geprüfte Fassung und wiederhole die Probe. Nach einem Halt oder
  Wechsel der Arbeitskopie gleiche die Paketliste erneut ab. Sperre bei Lücken
  nur abhängige Schritte. Unabhängige Serien dürfen im Platzlimit weiterlaufen.

#### B2-27 · Quellkopie und Paket getrennt prüfen

Bei C# 005 verlinkte die README in beiden Sprachen auf `bin/`. Der Ordner
enthielt lokal 53 Dateien. Git ignorierte alle 53. Die Dokumentationsprüfung
meldete `missing directory: bin`. B2-10 prüft die Schreibweise und Auflösung
des Pfads. Hier geht es darum, welche Dateien den Lesenden zur Verfügung stehen.

- Prüfe dieselbe Anleitung in einer frischen Quellkopie und im entpackten
  Lieferpaket. Vergleiche einen verfügbaren Ordner, einen leeren Ordner,
  einen nur lokal erzeugten Ordner und ein fehlendes Ziel. Melde Quelldatei,
  Linkziel, Prüfumfang und Grund für die Ablehnung vor der Übergabe.
- Verlinke in der Quellanleitung eine verfügbare Startanleitung. Erkläre
  dort, wie der Paketordner entsteht. Prüfe Paketlinks und erwartete Dateien
  am ausgelieferten Stand. Entferne in einer Testkopie eine Pflichtdatei.
  Die Paketprüfung muss die Lücke erkennen, auch wenn der Ordner existiert.

#### B2-28 · Rückverweise vor der Übergabe erkennen

Bei Swift 002 gehörte `plan.md` zum geprüften Umfang. Der Plan verlinkte
auf `autonomous-run-state.json`, den Laufzustand derselben Prüfung. B2-15
klärt, welche Fassung gilt. Auch eine aktuelle Fassung kann einen unzulässigen
Rückverweis enthalten. B2-10 bleibt für die Pfadauflösung zuständig.

- Prüfe schon im Entwurf in beiden Sprachfassungen einen direkten Verweis
  auf den eigenen Nachweis und einen indirekten über den Plan zum eigenen
  Laufzustand. Zeige die Verweiskette und sperre die betroffene Übergabe.
  Ein normaler Navigationslink zwischen zwei Handbuchseiten ist zulässig.
- Erkläre den Laufzustand im Plan als Text. Verwende für die Prüfaussage
  einen unabhängigen, zum Versuch passenden Beleg. Prüfe den korrigierten
  Stand erneut und stelle sicher, dass ein absichtlich wieder eingefügter
  Rückverweis erkannt wird. Bewahre den früheren Fehlversuch auf.

#### B2-29 · Wirksame Programmoptionen nachweisen

Bei Go 005 (PS-01) stand im Ausführungsbeleg `pwsh -NoLogo -NoProfile -NonInteractive`. Die Prüfung suchte nach der Zeichenfolge `pwsh -NoProfile`.
Der Abschlussbericht meldete eine Sperre, die Steuerung später `Completed`.
Prüfe bei solchen Widersprüchen den Beleg desselben Versuchs vor der Übergabe.

- Vergleiche das gestartete Programm und seine einzelnen Argumente mit den
  freigegebenen Regeln des Werkzeugs. Akzeptiere andere Reihenfolgen nur,
  wenn Bedeutung und Geltungsbereich gleich bleiben. Belege Start und
  Ergebnis mit der Versuchskennung. Speichere nur nötige, bereinigte Angaben.
- Prüfe zwei zulässige Reihenfolgen und als Gegenproben eine fehlende Option,
  die Option als Teil eines Skriptarguments und einen bloßen Textverweis.
  Keine dieser Gegenproben darf als Ausführung mit der Option zählen.
  Gilt ausdrücklich ein exakter Aufruf, prüfe ihn unverändert. Dokumentiere,
  welcher Beleg eine frühere Sperre aufhebt. Siehe B2-25.

#### B2-30 · Zustandsdateien während der Aktualisierung lesen

Beim Aktualisieren des Rust-Laufzustands fehlte die Datei kurzzeitig.
Nach der Wiederherstellung las die Warteschlange den Stand erneut.
Prüfe diesen Fall zusätzlich zur Startreihenfolge aus B2-23.

- Schreibe eine vollständige neue Fassung in eine temporäre Datei im selben
  Ordner und ersetze die alte in einem Schritt. Simuliere eine kurze Lücke
  beim Lesen. Begrenze die Zahl der Leseversuche und die gesamte Wartezeit.
  Ein unbekannter Stand darf keinen freien Platz vortäuschen.
- Prüfe vor dem Start unter derselben Sperre den aktuellen Versuch, den
  Stoppwunsch (B2-12), laufende Prozesse und freie Plätze. Lass zwei
  Steuerungen gleichzeitig nachrücken. Bei gültigem Stand und einem freien
  Platz darf genau ein Start erfolgen. Bei Stopp, dauerhaft fehlenden,
  beschädigten oder veralteten Daten darf kein unsicherer Start erfolgen.
  Protokolliere Grund und Wartezeit. Unabhängige laufende Serien bleiben aktiv.

#### B2-31 · Veraltete Programmversionen erkennen

Bei Swift 003 zeigte die Analyse (I1), dass eine frühe Kopie nach einem
erneuten Build veraltet sein konnte. Ein Build erzeugt das ausführbare
Programm. Die korrigierte Planung sieht Einzeltests direkt mit dieser
Ausgabe vor. Erst T043 kopiert die geprüfte Fassung. Ein tatsächlich
ausgeliefertes veraltetes Programm ist damit nicht belegt.

- Ergänze B2-04 und B2-08 um den tatsächlichen Startpfad. Vergleiche für
  denselben Versuch die Prüfsumme der geprüften Bauausgabe mit der Kopie
  im Paket und der Datei, die die Startanleitung aufruft.
- Lass in einer Testkopie nach einem neuen Build die alte Datei unter
  gleichem Namen liegen. Die Prüfung muss die Abweichung vor der Übergabe
  melden und diese sperren. Stelle die geprüfte Fassung in einem leeren
  Zielordner bereit. Wiederhole den Vergleich und den dokumentierten Start.

- Prüfe auch das bereitgestellte Abnahmepaket. Vergleiche für alle
  erwarteten Dateien Pfad, Inhalt und erforderliche Zugriffsrechte.
  Entferne in einer Testkopie ein Ausführungsrecht oder eine benötigte
  Datei. Der Fehler muss vor dem Start sichtbar sein. In B2 stimmten
  318 Dateien überein. Die 36/36 Aufrufe mit PowerShell 7 und Bash
  (sechs Pakete, zwei Shells, drei Fälle) liefen mit umgeleitetem `HOME`.
  Damit war die Funktion im vorbereiteten Test belegt. Ob die Anleitung
  allein zum richtigen Paket führt, prüft B2-40 gesondert. Dokumentiere
  lokale Werkzeugabhängigkeiten und prüfe Dialog und Formular getrennt
  (siehe [Abnahme](acceptance.md)).

#### B2-32 · Bereits vorhandene Verweisfehler einordnen

Bei Rust 005 ließen sich zunächst 36 ältere Verweise lokal nicht auflösen.
Die Nachprüfung fand 31 Ziele in Level 0. Vier Verweise in Vorlagen hängen
vom Ausgabeort ab. Ein Copilot-Verweis blieb lokal fehlerhaft. Treffer in
sieben Protokollzeilen wurden getrennt bewertet. Vier weitere Verweise
zum Übungsordner funktionierten zunächst nur im Paket (B2-27). Nach dem
Ergänzen der drei geprüften Dateien in der Quellkopie bestand die Nachprüfung.

- Ergänze B2-10, B2-15 und B2-27. Prüfe den gesicherten Ausgangsstand und
  den aktuellen Stand mit denselben Regeln je Quellkopie und Paket.
  Erfasse Quelle und Ziel. Trenne neue, bestehende und behobene Fehler
  sowie reine Protokolltreffer. Fehlt der Vergleichsstand, bleibt die
  Herkunft offen.
- Teste einen alten defekten Link im benötigten Startweg und einen neu
  defekten Link. Beide müssen die Übergabe sperren. Ein bloßer Pfad im
  Protokoll ist kein Link. Dokumentiere für Befunde außerhalb des Auftrags
  Umfang, Risiko, Zuständigkeit und Prüftermin. Das Alter allein rechtfertigt
  keine Ausnahme. Prüfe korrigierte Verweise erneut.

#### B2-33 · Aufgabenfortschritt während der Implementierung anzeigen

Bei Swift 003 waren am 31.12.2026 um 17:52 Uhr MEZ in `tasks.md` 26 von
60 Aufgaben abgehakt. In `autonomous-run-state.json` standen noch 0 von 60.
Später zeigten beide Quellen 60 von 60. Die Abweichung betraf die laufende
Anzeige und konnte bei einer reinen Abschlussprüfung unentdeckt bleiben.

**Beispiel für die Detailansicht aus B2-19 · Swift 004 am 31.12.2026**

| Uhrzeit (MEZ) | Phase | Aufgabenliste (`tasks.md`) | Gespeicherter Stand (`autonomous-run-state.json`) |
|---|---|---|---|
| 19:33 | Umsetzung | 55/78 | 0/78 |
| 19:39 | Umsetzung | 63/78 | 0/78 |
| 19:43 | Umsetzung | 76/78 | 0/78 |
| 19:46 | Validierung | 78/78 | 78/78 |

Der gespeicherte Zähler blieb während der Umsetzung auf dem Stand von
19:03 Uhr. Um 19:44:18 Uhr begann die Validierung. Um 19:46 Uhr waren
alle Aufgaben erledigt (100 %). Die Übergabe war noch offen. Deshalb
blieb der Gesamtstand bei 28 von 30 bestätigten Features (93,3 %).
Das Handbuch wartete auf die Übergabe.

- Ergänze B2-19 für `speckit.autonomous-status` und
  `speckit.parallel-autonomous-status`. Prüfe, ob die Ausführung den Zähler
  regelmäßig aktualisieren sollte oder ob die Statusabfrage die aktuelle
  Liste direkt auslesen kann. Beide Statusbefehle bleiben rein lesend.
- Ordne beide Quellen derselben Serie, demselben Feature und Versuch zu.
  Zeige bei Abweichungen beide Werte mit Quelle und Stand. Ist die Liste
  eindeutig zugeordnet und stabil lesbar, zeige ihre Zahl als vorläufigen
  Fortschritt. Bei fehlender, wechselnder oder fremder Liste kennzeichne
  den aktuellen Fortschritt als unbekannt. Übernimm weder null noch den
  höheren Wert ungeprüft.
- Vergleiche im seriellen und parallelen Lauf 26/60 gegen 0/60, dann
  26/60 gegen 26/60. Öffne eine Aufgabe erneut und prüfe den Rückgang
  auf 25/60. Teste eine alte Liste nach einem Neustart sowie 60/60 ohne
  bestätigte Übergabe. Die Zahl bestätigter Features darf dabei nie steigen.

#### B2-34 · Laufzeit und Autonomie im Abschlussbericht

In B2 lagen zwischen Stoppsignal und vollständigem Halt weitere Arbeitsschritte.
Ein freier oder reservierter Platz belegte noch keinen Arbeitsstart. Ergänze
die [Versuchsübersicht](run-report-template.md) und B2-19, B2-23 und B2-33.
Dokumentiere Quelle, Start und Ende mit Zeitzone je Versuch.

- **Autonomous Run Governance** erfasst die Dauer je Serie (in B2 je Sprache),
  Feature und Spec-Kit-Phase. Weise Fehlerkorrekturen, Wiederholungen und
  Nachprüfungen sowie Dokumentation und PDF-Erstellung getrennt aus. Zähle
  Teilzeiten nur einmal. Wiederholungen erhöhen die Zahl fertiger Features
  nicht. Zähle manuelle Eingriffe mit Anlass getrennt von Freigaben und
  angeordneten Stopps oder Fortsetzungen.
- **Parallel Autonomous Run Governance** misst, wie lange startbereite Serien
  auf freie Plätze warten. Wartezeit auf Vorgänger bleibt getrennt. Teile
  belegte durch verfügbare Platzzeit außerhalb vollständiger Pausen. Zähle
  jede Minute pro Platz höchstens einmal. Beachte Änderungen der Kapazität.
- **Project Statistics Governance** berechnet die Bruttodauer vom Startbefehl
  bis zur letzten bestätigten technischen Übergabe aller Features (B2 30/30).
  Zähle parallele Abschnitte einmal. Ziehe für die Nettodauer nur vollständige
  Pausen vom Halt der letzten Serie bis zum ersten tatsächlichen Wiederanlauf
  ab. Fasse überlappende Pausen zusammen. Vorbereitung, persönliche Abnahme
  und Bereinigung stehen separat. Die Nettodauer enthält auch Wartezeiten.
- Schätze den Zeitgewinn für denselben Arbeitsumfang. Addiere vergleichbare
  Ausführungszeiten je Serie ohne Platzwartezeit und ziehe die entsprechende
  parallele Dauer ab. Teile für den autonomen Anteil die Ausführungszeit ohne
  menschlichen Eingriff durch die gesamte Ausführungszeit, jeweils je Serie
  summiert und ohne Wartezeiten. Nenne die Datenabdeckung. Bei Lücken im
  Nachweis gilt „nicht ermittelbar“. Die Zahl der Eingriffe allein genügt
  für diesen Anteil nicht.

**Rechenprobe mit Beispieldaten.** Zwei Serien arbeiten gleichzeitig je
10 Minuten auf drei verfügbaren Plätzen. Bei 5 Minuten gemeinsamer Pause
sind das 15 Minuten brutto, 10 Minuten netto und 20 von 30 Platzminuten
(66,7 %). Das serielle Modell ergibt 20 Minuten, also 10 Minuten Zeitgewinn.
Ohne Angaben zu Eingriffen bleibt der autonome Anteil offen.

**Messgrenzen aus B2.** Nutze für beide Wiederaufnahmen den ersten
belegten Arbeitsstart (`WorkerStarted`). Bei Go begann die Modellphase
7,518 Sekunden später. 88/90 Versuche und 338/346 Phasen hatten beide
Zeitangaben. Fehlt ein Ende, kennzeichne die Dauer bis zur letzten
belegten Aktivität als Untergrenze oder lasse die Dauer offen.
Rechne vor dem Runden. Vergleiche die Summe der belegten Zeiten mit
der Zeit, in der mindestens eine Serie arbeitete. Die geschätzten
54,8 % Zeitgewinn sagen nichts über den Anteil autonomer Arbeit aus.

#### B2-35 · Eindeutiger Abschluss nach einer Nachprüfung

Bei Swift 005 steht im Zwischenbericht des ersten Versuchs weiterhin
`Blocked` mit 71/74 Aufgaben. Im zweiten Versuch wurden sieben geprüfte
Phasen übernommen und 74/74 Aufgaben erreicht. Die frühere Steuerung
und der erste Rust-Fehlversuch blieben als historische Belege erhalten.

- Ergänze B2-13, B2-21 und B2-33 um einen Abschlussindex. Ordne jeder
  Kombination aus Serie und Feature genau eine gültige Übergabe zu.
  Verknüpfe Auftrag, Versuch, Vorgänger, Arbeitsstand, Prüfsummen,
  Dokumentationsprüfung und unabhängige Bestätigung. Begründe, welche
  Phasen übernommen wurden. Prüfe deren Eingaben erneut.
- Teste alte Einträge wie „läuft“ oder „gesperrt“ neben einem bestätigten
  Folgestand. Weder der jüngste Zeitstempel noch eine volle Aufgabenliste
  reicht aus. Fehlt die Verbindung oder widersprechen sich zwei gültige
  Ergebnisse, kennzeichne den Stand als ungeklärt. Bewahre frühere
  Berichte unverändert auf. Zähle 30 Übergaben bei 90 Versuchen genau
  einmal je Feature. Nenne Korrekturen an der Steuerung und die Grenzen
  der Aussage zur autonomen Ausführung.

#### B2-36 · Terminalbild, Ausgabedaten und Abbruch

Bei Swift 004 sahen zehn unterschiedliche Datenströme auf dem Bildschirm
gleich aus. Bei Swift 005 fehlte bei der direkten PowerShell-Umleitung
eine Leerzeile (637 statt 638 Byte). Die Aufzeichnung des gesamten
Shellprozesses erhielt alle 638 Byte.

- Lege je Test fest, ob Bild, Text oder unveränderte Bytes maßgeblich sind.
  Prüfe die Aufzeichnung vorab mit Leerzeilen und Zeilenenden. Vergleiche
  Standardausgabe, Fehlerausgabe und Rückgabecode getrennt. Bei Byteprüfung
  keine Abweichung durch nachträgliche Textumwandlung verdecken.
- Prüfe in beiden Shells den Abbruch mit Strg+C vor dem Absenden und einen
  weiteren Befehl in derselben Sitzung. Vergleiche die Terminaleinstellungen
  davor und danach mit `stty -a`. Unter macOS zeigt `pendin` das
  Terminalflag `PENDIN` für die erneute Anzeige noch ausstehender Eingaben.
  Bei Swift 005 wechselte es in Bash in vier von vier Fällen von `-pendin`
  (aus) zu `pendin` (an). In PowerShell blieb der Zustand viermal gleich.
  Wiederhole den Vergleich in frischen Sitzungen. Protokolliere je Shell
  den Wechsel, die sichtbare Eingabe und die Verarbeitung der nächsten Zeile.
  Die Ursache ist offen. Tastensequenzen gehören ins Runbook (B2-02, B2-20).

#### B2-37 · Scanner-Treffer in mitgelieferten Laufzeiten

In drei Java-Laufzeiten meldete Gitleaks je zwei Stellen in
`java.security`. Die vollständigen Dateien entsprachen der geprüften
JDK-Vorlage. Die Werte in Zeile 994 und 1021 waren öffentliche Grenzwerte
für TLS und QUIC. Diese Bewertung gilt nur für die geprüfte Fassung.

- Ordne jeden Treffer seiner Paketkopie, Version und Prüfsumme zu.
  Belege die Herkunft der Referenz und die fachliche Bewertung ohne
  sensible Inhalte. Dokumentiere Einzelentscheidung und Zuständigkeit.
- Ändere in einer Testkopie eine Datei bei gleichem Namen und gleicher
  Fundstelle. Die alte Bewertung darf nicht übernommen werden. Bei
  fehlender Referenz oder ungeklärtem Fund bleibt die Prüfung offen.
  Keine pauschale Ausnahme für Dateien, Verzeichnisse oder Scannerregeln.

#### B2-38 · Den Paketpfad im Prüfprozess nachweisen

Bei der Erneuerung von Rust 004 fehlte im verwendeten Standardverzeichnis
`bumpalo 3.20.4`. Cargo brach mit Code 101 ab. Der vorbereitete Bestand
war vollständig. Erst mit dem richtigen Pfad konnte die unabhängige Prüfung
alle 189 externen Pakete aus `Cargo.lock` offline auflösen.

- Ergänze B2-26 und B2-22. Prüfe bei jeder Nachprüfung aus dem tatsächlichen
  Prüfprozess, welchen Paketbestand er liest. Vergleiche dessen Herkunft,
  Versionen und Prüfsummen mit der freigegebenen Liste. Halte den Nachweis
  ohne private Pfade fest. Trenne Paketauflösung und erfolgreichen Bau.
- **Gegenprobe.** Stelle in einer isolierten Kopie zwei Verzeichnisse bereit.
  Das Standardverzeichnis enthält ein indirektes Paket zu wenig. Wähle es
  absichtlich aus. Die Prüfung muss den Fehler ohne Netz- oder privaten
  Ersatzbestand melden. Wähle im selben Prüfkontext den vollständigen
  Bestand, prüfe erneut und bewahre beide Ergebnisse auf. Bis zur gültigen
  Bestätigung warten die abhängigen Schritte.

#### B2-39 · Eine leere Stückliste für Programmdateien klären

Bei Rust 004 fand der Scan der drei Programmdateien keine Komponenten.
Die unabhängige Prüfung hielt an. Eine ergänzende Softwarestückliste
(SBOM) im Format CycloneDX verband die drei Dateien mit zwei lokalen
Paketen und 162 externen Paketen für macOS. Dazu gehörten auch Bau- und
Testabhängigkeiten. Die drei Programme stimmten in Bauausgabe, Archiv
und Abnahmepaket bytegenau überein. Rust 004 und 005 bestanden danach.

- Vergleiche den Scan mit Paketliste und Abhängigkeiten des Zielsystems.
  Belege die Zuordnung zur geprüften Ausgabe mit Prüfsummen (B2-31).
  Kennzeichne getrennt, was zum Bauen oder Testen benötigt wurde und was
  nachweislich im Programm steckt. Die genaue Auswahl des Linkers, der
  Programmteile zusammenfügt, blieb hier offen.
- **Gegenprobe.** Prüfe ein Programm mit bekannten Abhängigkeiten und
  leerem Scan. Halte die Übergabe bis zur unabhängigen Klärung an. Bewahre
  den leeren Scan neben der Ergänzung auf. Tausche in einer Testkopie eine
  Programmdatei aus. Die frühere Zuordnung darf nicht mehr gelten. Prüfe
  auch einen belegten Fall ohne externe Abhängigkeiten.

#### B2-40 · Handbuchstart ohne vorbereitete Testumgebung

Bei der Abnahme von B2 suchte die PowerShell-Anleitung für C# unter
`$HOME/CalcCSharp`. Das Paket lag im Berichtsordner unter `Abnahme/CalcCSharp`.
`Set-Location` scheiterte vor der ersten Rechnung. Die Vorbereitung in
B2-31 hatte den falschen Pfad verdeckt.

- Prüfe das fertige PDF und `QuickStart.md` jeweils allein, auf Deutsch
  und Englisch. Beginne für jeden Weg in einer frischen Sitzung ohne
  Profil, einmal im echten Benutzerordner und einmal in einem fremden
  Ordner. Lass `HOME` unverändert. Verwende nur die sichtbaren Schritte
  des jeweiligen Dokuments, zuerst in PowerShell 7, getrennt davon in Bash.
  Keine vorab gesetzten Variablen, zusätzlichen Startdateien oder
  stillschweigenden Ordnerwechsel durch das Prüfskript.
- Nenne Zielgerät, Voraussetzungen, Zielordner und erwartete Ausgabe.
  Persönliche Pfade gehören nur in private lokale Fassungen. Protokolliere
  je Versuch Dokumentfassung, Sprache, Plattform, Shell, Ausgangsordner,
  erreichten Ordner, gestartete Datei, Ausgabe und Rückgabecode.
  Gleiche die Datei mit dem geprüften Paket ab (B2-31).
- Lass in einer isolierten Testkopie den Zielordner fehlen. Lege im
  Ausgangsordner ein gleichnamiges Testprogramm ab, das einen Start
  protokolliert. Die Anleitung muss den fehlenden Ordner klar melden
  und vor dem Programmstart anhalten. Prüfe, dass kein Start erfolgte.
  Sperre bei Abweichungen die betroffene Übergabe bis zur Gegenprobe.

Bei den korrigierten B2-Fassungen gelangen auf macOS 24/24 Starts aus
den QuickStarts (sechs Pakete, zwei Shells, zwei Ausgangsordner).
`1 divide 2` ergab `0.5`. Bei Java ergänzte der Test die Rechnung nach
dem Startblock. Die Startzeilen beider Sprachen wurden mit
dem PDF-Text verglichen. Diese Messung prüfte weder eigenständige
PDF-Starts noch einen fehlenden Zielordner.

**Nachprüfung für C# zu B2-40 und B2-45 bis B2-47.** Auf macOS gelangen
16/16 Starts mit Hilfe und `1 divide 2` aus dem Text von PDF und QuickStart
(Deutsch und Englisch, PowerShell 7 und Bash 5, je zwei Ausgangsordner).
Beide Ausgaben enthalten die 53 geprüften Dateipfade und SHA-256-Werte.
In acht isolierten Versuchen mit fehlendem Ziel startete kein Ersatzprogramm.
Bei `6 divide 0` kam `zero` auf dem Fehlerkanal und Code 2 ohne Ergebnis,
bei `6 divide 2` das Ergebnis `3` und Code 0. Die Codes gelten für dieses
Paket.

**Nachprüfung für Java, Rust, Go, Python und Swift.** Auf macOS gelangen
80/80 Starts einschließlich Fehler und Korrektur mit derselben Kombination
aus Format, Sprache, Shell und Ausgangsordner. In 40 zusätzlichen Proben
fehlte der Zielordner. Geprüft wurde nur der erste Block. Bash erklärt den
Stopp und führt bei fehlendem Ziel die Python-Prüfung nicht aus. PowerShell
meldet den fehlenden Pfad. Erst nach dem geprüften Ordner und dem
ausdrücklichen `OK` darf der nächste Programmblock folgen. Das Kopieren
aus einem PDF-Betrachter und die Bedienung mit Assistenztechnik bleiben offen.

### Stopp und Wiederaufnahme erneut erproben

Beim ersten Halt erfasste die Steuerung den Wunsch binnen 92 ms. Swift
erreichte die Sperre vor der Validierung erst rund 31 Minuten später.
Der Gesamtstatus lautete `Failed`. Beim Wiederanlauf blockierte eine
historische Dokumentationsprüfung. Später war eine Statusdatei kurz nicht
lesbar. Die Ursache dafür ist offen. Die folgenden Prüfschritte ergänzen
[Start und sichere Wiederaufnahme](README.md#start-und-sichere-wiederaufnahme).

1. **Vor dem Signal.** Thorsten bestimmt Halt und Wiederaufnahme getrennt.
   Pro Sprache den zuständigen Koordinator, aktuelle Kampagne, Versuch, Phase,
   letzten bestätigten Schritt und nächste zulässige Aktion erfassen. Auch
   wartende Nachprüfungen, reservierte Plätze und frühere Teilkampagnen erfassen.
2. **Beim Halt.** Zeiten mit Zeitzone für Auftrag, Eingang je Koordinator,
   letzte Aktion und sicheren Halt je Serie festhalten. Jeden nach dem Signal
   begonnenen Schritt prüfen. Bis zur Freigabe müssen alle Startwege gesperrt
   bleiben, auch nach Neustart. Prüfe, dass keine Schreibvorgänge mehr laufen.
3. **Sichern und gegenprüfen.** Den Stand dauerhaft und getrennt vom Bericht
   aufbewahren. Stoppmarker, Aufträge, Warteschlangen, Versionen, Aufgaben,
   Arbeitskopien samt noch nicht committeten Änderungen, benötigte ignorierte Rohberichte,
   Originalprogramme und Quittungen inventarisieren. Anmeldedaten ausschließen.
   Wiederherstellung in getrennter Kopie anhand der SHA-256-Liste prüfen.
   Originale unverändert lassen. Eine fehlende Datei nur in der Testkopie
   simulieren (B2-04, B2-08 bis B2-10). Trenne Dateivergleich, Start aus der
   Kopie und Wiederanlauf nach Systemneustart. Bei B2 wurden Inhalte und
   Berechtigungsbits auf demselben Datenträger geprüft. Start aus der Kopie,
   Systemneustart und erweiterte Dateirechte blieben offen.
4. **Nach ausdrücklicher Freigabe.** Zuerst lesend prüfen, dann nur gültige
   Schritte übernehmen. Bei Abweichung die kleinste betroffene Phase und ihre
   Abhängigkeiten bestimmen. Vor dem ersten Aufruf prüfen, ob der Stopp zur
   freigegebenen Kampagne gehört und kein neuer Stopp vorliegt. Eine während
   der Wiederaufnahme eintreffende Stoppanforderung hat Vorrang. Freigabe und
   Bindung an den geprüften Stand im Protokoll festhalten.
   Unabhängige Serien dürfen bei geklärter Belegung
   weiterlaufen. Belegte, reservierte und freie Plätze gemeinsam abgleichen.
   Eine wartende Serie nach Freigabe wieder ihrer Priorität entsprechend
   einreihen. Doppeltes Resume darf keinen zweiten Start auslösen (B2-07).
5. **Erfolg belegen.** Je Serie Freigabe, Startberechtigung, ersten tatsächlichen
   Aufruf und nächste bestätigte Übergabe getrennt belegen. Bei bereits
   abgeschlossener Serie keinen Neustart erwarten. Pausenzeit, Prüfzeit und
   Warten auf Kapazität getrennt messen. Im [Rückblick](run-report-template.md)
   unverändertes Preset, lokal korrigierte Steuerung und manuelle Eingriffe
   unterscheiden. Gegenproben und persönliche Abnahme getrennt führen.
   Alle Ressourcen bis zum gesonderten Bereinigungsauftrag erhalten.

## English

**Open for review after B2.** The eight questions come from source inspection.
The proposals also draw on B2 observations. New preset rules remain undecided. Compare each idea with
the installed version at review time. Record existing coverage, gaps and a
counterexample in the [retrospective](run-report-template.md). Only rules
that apply across projects belong in presets. Frameworks, keystrokes and
calculator examples stay in the [runbook](README.md).

| Preset | Review question and check |
|---|---|
| Autonomous Run | Does changing expected output require an explanation? Replace an expected value in a test copy without justification and check the response. |
| A11Y | Does evidence distinguish semantic reading order, actual operation and assistive technology? Test correct text order with incorrect focus. |
| Secure Development Assurance | Do suppressed errors and safety exceptions need a verifiable reason? Compare justified and unjustified cases. |
| Constitution | Can each enforced rule be traced to its purpose and check? Look for a check with no corresponding rule. |
| Agent Parity | Can several agents share one source? Check divergent copies and files generated on platforms without symbolic links. |
| Architecture | Are obsolete assumptions in tests and documentation detected after an architecture change? Retain a conflicting old check in a test copy. |
| Cross-Platform | Does a platform-specific failure lead to a relevant regression test? Check how a missing native run is recorded. |
| Project Statistics | Are execution environment and test type counted separately? Compare simulation, a native run and a repeated test. |

### Proposals for the joint B2 review

**After Thorsten personally accepts B2 as a whole and before any cleanup**,
review the proposals using the retained packages, working copies and test
logs. Use the eight questions above. Record current coverage, evidence or gaps,
benefit, effort, risk and a recommendation per ID in the
[final report](run-report-template.md). Consolidate duplicates, distinguish
acceptance issues from future improvements and agree on decisions with
Thorsten. Implementation and [cleanup](acceptance.md) each need a separate request.

| ID | Priority | Scope and check |
|---|---|---|
| B2-01 | High | **Architecture and Secure Development Assurance.** Trace a rule from its rationale in an architecture decision record (ADR) to an executable check and an independent counterexample. When replacing a rule, identify obsolete exceptions and tests. Link existing evidence and retain its history. |
| B2-02 | High | **Level 0 and A/B runbook.** Compare input, focus, resizing and error recovery across all six language tracks. Assess a shared interaction contract with one adapter per framework. Compare expected and observed screen content at each step without requiring identical styling. |
| B2-03 | Medium | **A11Y and A–D runbook.** Use the same case ID to link semantic checks to separate keyboard, screen reader and Braille observations. Keep missing checks open. Automated results alone cannot establish conformance. Swift 005 shows why visible page margins and text selection on the cover need separate checks. PDFKit selection, VoiceOver and braille tests remain open. |
| B2-04 | Medium | **Cross-Platform and CI/CD.** Separate test outcome from origin. Count executed, skipped and reused checks separately. Assess building one package per exact build configuration. Before reuse, match source state, platform, architecture, toolchain, dependencies, options and package digest. Required checks remain mandatory. Label substitute checks with the case ID, reason and remaining gap. Swift covered 112 of 120 cases directly and eight through the command line. Check which interface requirements remain open. |
| B2-05 | Low | **Agent Parity.** First check whether the independent inventory and parity checker detect a stale copy. Monitor shared source approaches and Windows portability. No switch to symbolic links is planned. |
| B2-06 | Low | **Level 0 and programming handbooks.** Use a relevant exercise to check whether learners can predict an outcome, make a change and verify the result themselves. Expand the [existing practice section](../../programming-handbooks.md) only for a demonstrated gap. Test the instructions in fresh practice copies. For readers from their first training year onwards, check the goal, input, expected result and recovery for each step. Link to further detail for experienced developers (B2-41 to B2-44). Check debugger launch, breakpoint, variables, resume and result separately. Swift 005 passed the LLDB recheck in four copies. Keep the warning about expression evaluation visible. |
| B2-07 | High | **Autonomous Run Governance and Parallel Autonomous Run Governance.** Check how reissuing a handoff affects dependent evidence. See the test below. |
| B2-08 | High | **Autonomous Run and Cross-Platform.** Rust 003 lacked the original build artifact for a byte comparison. Identify files needed by the next step before handoff. Restore them with provenance and digests in an empty working copy. A missing original should be reported before building. A fresh build cannot establish identity with a missing original. |
| B2-09 | High | **Secure Development Assurance and Security Scan.** C# 004 reported a missing .NET lockfile and Java 004 failed the compiler check. Check dependencies and compiler options early in the actual verification directory. Compare complete and incomplete packages. Can the diagnostic distinguish packaging errors from product defects? |
| B2-10 | High | **Autonomous Run and Parallel Autonomous Run.** The documentation path reported for Swift 002 contained an unexpected quotation mark. Compare expected and detected paths. Test filenames with spaces, quoted Markdown links, directories and missing targets. Valid links should resolve, while missing or disallowed targets must block handoff. See B2-27 for review scope. |
| B2-11 | High | **Autonomous Run and A11Y.** Go 004 omitted the digit limit and correction advice despite a completed task list. Check whether validation routes a reproducible defect back to the authorized implementation phase. Preserve the failed attempt, then repeat the exact case and affected checks after the fix. Stop if authorization is missing or the retry limit is reached. |
| B2-12 | High | **Autonomous Run and Parallel Autonomous Run · Stop.** Check for a stop before each new phase, model preflight, retry and handoff, including separate queues. Let an in-flight step reach its safe boundary. Check that a repeated stop has no further effect and completed work is retained. |
| B2-13 | High | **Parallel Autonomous Run · State reconciliation.** Compare each series’ last attempt, local work, live processes and queue. Separate stop request, confirmed pause and actual failure. A terminated process without a result remains unresolved. Test a failure coinciding with a stop and a stale running state. |
| B2-14 | High | **Parallel Autonomous Run · Reliable state files.** Test atomic file replacement and transient read failures in a copy. Retry only the read a bounded number of times. Never dispatch with persistently missing, corrupt or inconsistent state. Verify lock ownership and validity before dispatch. |
| B2-15 | High | **Autonomous Run and Agent Parity · Document revisions.** Check each historical revision against its archived attempt and the current revision against the full current scope. Distinguish historical references from active expectations in specifications and plans. Test a valid addition and a real contradiction. Move from Validate to Retrospective only after documentation checks pass. See B2-28 for independent evidence. |
| B2-16 | High | **Cross-Platform, Model Routing and Security Scan · Environment and validity.** Before resuming, compare profiles, installed versions, role access, services, runtime paths and offline packages in the actual working directory. Recheck tool changes and receipt expiry after waiting. Renew affected independent confirmations before use. |
| B2-17 | High | **Autonomous Run · Retry from the first unverified step.** Resolve paths without writes. Before the first tool call record intent with unique attempt and invocation IDs, then record effects. Test duplicate calls, missing prior entries and exit code 0 with a blocked result. Reconcile unknown effects first. |
| B2-18 | Medium | **Project Statistics · Avoid double counting.** Compare the clean baseline with the preserved working state. Report untracked files separately. Count reused phases, retries, replays and manual interventions separately. Verify that measuring again preserves edits and counts each handoff once. |
| B2-19 | High | **Autonomous Run Governance and Parallel Autonomous Run Governance · Cross-platform status reports.** Adopt the B2 reporting format in both status commands. Compare reports for the same test state on macOS, Windows and Linux/Ubuntu without personal agent instructions. |
| B2-20 | High | **Autonomous Run and Parallel Autonomous Run · Stalled test processes.** Exercise the cleanup path that failed. Keep the handoff pending until timely termination of the test's own processes is verified. |
| B2-21 | High | **Autonomous Run and Parallel Autonomous Run · Repeated interruptions.** Check that each series resumes from its last valid state after several failures and pauses, even when the previous step issued a new handoff. |
| B2-22 | High | **Security Scan, Autonomous Run and Parallel Autonomous Run · Renew review receipts when needed.** Plan independent checks before technical handoffs. Preserve the completion record and check again before technical reuse. |
| B2-23 | High | **Parallel Autonomous Run · Approval and actual start.** Identify series still waiting for a slot after approval, even when their local state still says paused. |
| B2-24 | High | **Autonomous Run and Project Statistics · Reopen a task.** Check that the task list, review phase and statistics agree after a failed check, even after another pause. |
| B2-25 | High | **Security Scan, Autonomous Run and Parallel Autonomous Run · Use a renewed receipt.** Check which receipt the next step actually used. |
| B2-26 | High | **Cross-Platform, Secure Development Assurance, Security Scan and Autonomous Run (serial and parallel) · Complete package preparation.** Before starting, check the packages for every planned step in its working environment. Verify offline use for later features too. |
| B2-27 | High | **Autonomous Run and Parallel Autonomous Run · Link visibility.** Extend B2-10 by checking whether the target is available in the source checkout or only in the delivered package. |
| B2-28 | High | **Autonomous Run and Parallel Autonomous Run · Independent evidence.** Extend B2-15 by checking whether a chain of references leads back to the review itself or its own run state. |
| B2-29 | High | **Autonomous Run and Cross-Platform · Program options.** Check which options took effect when the program ran. Distinguish valid option orders from a mention in text. |
| B2-30 | High | **Parallel Autonomous Run · State files.** Check that the queue safely retries a read when a state file briefly disappears and starts each eligible series at most once. |
| B2-31 | High | **Autonomous Run and Cross-Platform · Program version.** Check that the program launched and the copy delivered both match the tested build output. |
| B2-32 | High | **Autonomous Run and Parallel Autonomous Run · Existing broken links.** Compare the starting point with the current version. Check how each issue affects handoff. |
| B2-33 | High | **Autonomous Run and Parallel Autonomous Run · Progress during implementation.** Compare the task list with the saved count for the same attempt. Show differences in both status reports. |
| B2-34 | High | **Project Statistics Governance, Autonomous Run Governance and Parallel Autonomous Run Governance · Duration and autonomy.** Report evidence for elapsed time, waiting, capacity use and interventions. Label the serial comparison as an estimate. |
| B2-35 | High | **Autonomous Run and Parallel Autonomous Run · Completion after a recheck.** Link the earlier failed attempt to the confirmed final state of each feature. |
| B2-36 | High | **Cross-Platform and Autonomous Run · Terminal output.** Check screen content, exact output bytes and return to the shell separately. |
| B2-37 | High | **Security Scan and Secure Development Assurance · Runtime file findings.** Check each finding against a trusted original. |
| B2-38 | High | **Cross-Platform, Security Scan and Autonomous Run (serial and parallel) · Package path during rechecks.** Verify which offline cache the independent checking process actually uses. |
| B2-39 | High | **Security Scan and Secure Development Assurance · Inventory coverage.** Investigate empty binary scans and tie supplementary evidence to the exact executables. |
| B2-40 | High | **Autonomous Run, Parallel Autonomous Run and Cross-Platform · Starting from the handbook.** Test the PDF and QuickStart separately from the real home folder and an unrelated folder. If the target is missing, no program may start. |
| B2-41 | High | **Level 0 · Language folders.** Extend B2-06 and B2-40. The `Probe` folder was occupied. Use a distinct name per language such as `Probe_CSharp`. Verify a repeated copy stops without overwriting work. |
| B2-42 | High | **Programming handbooks · VS Code arguments.** C# lacked instructions for setting three arguments before F5. Show the file, folder, selection and separate inputs. Test a single combined argument as a failure case. Checking a configuration does not prove a stop in the editor. |
| B2-43 | High | **Cross-Platform · Terminal debugger.** C# lacked an LLDB walkthrough. Check arguments, stop, call stack, resume, result and return. A stop at native .NET entry on a Mac is independent of the C# source breakpoint in the editor. Use the actual build options and source revision to check whether a value is available at the stop. Distinguish launch arguments from local variables. |
| B2-44 | High | **Level 0 · Useful diagnostics.** The fixed `Probe / Check` marker showed no values. Explain purpose and location. Compare diagnostic and result for two synthetic inputs. Verify the starting state after removal and rebuild. |
| B2-45 | High | **Level 0 · Checks before starting.** In C# the checks followed the self-tests. For each language in the PDF, QuickStart and web guide, follow the path from language selection through prerequisites, expected values and stop conditions to the first call. Even `--help` launches the program. Move a required check after launch in a test copy. The learner review must catch this. |
| B2-46 | High | **Level 0 · One command block per shell.** PowerShell and Bash shared blocks for the exit code, dialogue and form. Copy each labelled block separately into its own shell in each format, including later pages. Keep input to the program separate. As a negative test, detect a Bash line in a PowerShell block. |
| B2-47 | High | **Level 0 · Explain the exit code.** An unexplained number after an error looked like a result. Compare the result, diagnostic and process status separately after a failure and a correction. Follow [PS-01](shell-examples.md#ps-01) to read the numeric process code and check it immediately in Bash. Detect a status overwritten by another command. |
| B2-48 | High | **Level 0 · Name keyboard exercises by learning goal.** “The 28 form keys” counted inputs including repeats and combinations. Name the task. Before the first sequence, explain the initial state, visible field labels, focus and keys. In the PDF and QuickStart, check that single steps, repeated presses and keys held together are easy to tell apart. Replay the sequence with the delivered package through error recovery and exit. |
| B2-49 | High | **Level 0 · Explain debugger warnings in context.** Extend B2-43. For C#, LLDB reported `no locations (pending)` before launch. Initially only `launched` appeared after `run`. Show the warning next to the command that triggers it, separate from input. Check the stop reason and target function. Compare with a manual interruption and a run that misses the breakpoint. Document a safe next step for each state. The personal C# recheck succeeded in VS Code and then in LLDB. The cause of the earlier stall remains unknown. |

#### B2-07 · Resuming after a reissued handoff

In B2, evidence for step 002 still referred to the previous version after
step 001 issued a new handoff. This affected the verified change set in C#
(AEI109) and the digest in the Go specification and plan (AEI104).

- **Autonomous Run Governance.** In a test copy, compare an unchanged handoff,
  one with new metadata and one with changed content. Which evidence depends
  on each change? Preserve the previous version and its verification basis.
  Recheck every affected claim against the new state. Replacing the digest
  alone is insufficient.
- **Parallel Autonomous Run Governance.** Use two affected series and one
  independent series. Check that independent work continues. Can each affected
  series resume exactly once when its recheck passes and a slot is free?
  A stop request or missing confirmation must prevent a restart. Measure how
  long a slot stays idle once a series is eligible. Record the reason for
  waiting, start and confirmed handoff per series. Compare the separate local
  coordinators used in B2 with a single unmodified coordinator. Check automatic
  backfill and enforcement of the shared concurrency limit in both cases.

#### B2-19 · Status reports for serial and parallel runs

- `speckit.autonomous-status` shows one row per feature in sequence.
  `speckit.parallel-autonomous-status` shows one row per series, project or
  language and one column per feature. Include occupied and maximum slots,
  the queue and the order in which work will start.
- Start with a summary, date, time and time zone. Show each feature’s phase,
  completed and total tasks, and status with a text legend. Distinguish task
  completion, preflight, confirmed handoff and personal acceptance.
- Follow the overview with a detailed view of each active or blocked
  feature. List the phases, their status and the time of the last change.
  Show completed and open tasks, key test results, pending confirmations
  and the next step. Link the evidence. Show both task counts from B2-33
  over time with timestamps. Use a separate bar with counts and a percentage
  for task progress. Only confirmed handoffs count towards overall progress.
- For each blocker, state the cause, fix, recheck and pending confirmation.
  Show current and next work. Distinguish a stop request, an actual pause
  and a resume.
- Compare confirmed features, total, percentage and counts by status with
  the previous report. Count each feature once. Link evidence and flag
  missing, stale or conflicting data.
- Test both commands read-only with a retry and a completed task list
  without a confirmed handoff. Neither case should raise the confirmed
  feature count. Compare statuses and counts across platforms. Report
  missing native checks separately.

- Use the [report template](run-report-template.md#status-en) with bars and equivalent text for all four IT occupations.

#### B2-20 · Process cleanup after a test failure

In Go 004 (T006), cleanup after the `short escape` decoder error exceeded
the 15-second deadline and waited until the global timeout at about
600 seconds. The retry confirmed rejection of the test selection.
It did not exercise the failing cleanup path.

- Reproduce the failure in isolation with a deliberately stalled child.
  Show that the affected cleanup path ran. Keep the initial failure and
  the targeted recheck as separate evidence.
- Verify that the test process and its descendants exit within the
  configured deadline. Record the deadline, elapsed time, final state and
  any remaining processes. An independent control process must remain unaffected.
- Keep the handoff blocked if evidence is missing or the deadline expires.
  A passing run on a different path cannot close the finding.

#### B2-21 · Resuming after several failures and pauses

During the second B2 restart, local launch scripts still expected the first
attempt and an unchanged predecessor. Identify gaps in the local scripts
and the installed preset separately.

- **Serial.** In a test copy, let two attempts fail. Pause, approve a resume,
  renew the previous handoff and pause again. Keep each attempt with its ID
  and evidence.
- **After the second approval.** Compare actual work with the last valid
  handoff. Check dependencies, hashes and expiry times. Revalidate changed
  or expired evidence. Continue at the first unverified step. If the order
  is unclear, block the affected series and identify the missing evidence.
- **Parallel.** Add a queued series and a completed one. Supply an outdated
  status and repeat the same approval. Check that completed work stays idle,
  the queue is preserved and each eligible series starts once when a slot is
  free. A new stop takes priority. Record the start and handoff separately
  for each attempt (B2-07 and B2-12 through B2-18).

#### B2-22 · Renew review receipts when needed

In B2, ten of the 19 confirmed handoffs had expiry times within 27 seconds
of each other. Use a test copy to check whether the controller acts in time
during a run. This builds on checks at resume (B2-16) and checks after a
handoff changes (B2-07).

- **Plan.** Record the reviewed version, earlier steps and expiry time with
  time zone for each step. Find the earliest expiry in the chain needed
  for the next technical handoff. If validity does not cover that handoff
  plus a safety margin, automatically schedule an independent recheck
  within the approved scope. Work back from the next use or expiry,
  whichever comes first. Allow for waiting time, review duration, available
  slots and delays. Update the plan after each handoff and pause.
- **Check.** Have an independent reviewer check the sources and affected
  dependencies. Keep both receipts. Changing the date alone is insufficient.
  Before each use, check that the receipt is still valid and matches the
  current version.
- **Test.** Let several receipts expire in the queue and during a pause.
  Delay one review and change an earlier handoff. Block only dependent steps
  while valid evidence is missing. Independent work may continue within the
  slot limit. A stop takes priority. After approval and successful review,
  each eligible step may start exactly once.
- **Report.** Show the next deadline, checks in progress, renewed receipts and
  remaining blocks for each series (B2-19). Count each confirmed feature
  only once, even after renewal.
- **After the final technical handoff.** Keep a lasting record of the
  version, checksums, policy, results, deadlines and earlier steps.
  The six original B2 deadlines fell between 15:18:35 and 15:23:53 CET
  on 1 January 2027. Later expiry leaves that record intact. Personal
  acceptance, retrospective review and archiving alone trigger no
  periodic rechecks.
- **Technical reuse.** Before resuming, handing off again or making a
  new delivery, check the version, applicable policy and all required
  earlier steps. If evidence has expired or changed, have the affected
  steps independently rechecked in dependency order. Show which chain
  was used (B2-25). Report historical completion, current eligibility
  for reuse and personal acceptance separately.
- **Test after completion.** In a test copy, let the earliest deadline
  pass. Reading the report and performing personal acceptance must leave
  all review processes idle. Then request technical reuse. An expired
  earlier receipt must block reuse even if the last individual report
  is newer. Check that reuse succeeds only with a valid chain and that
  the handoff count stays the same.

#### B2-23 · Who is waiting and who is working?

After approval, Java and Swift were queued. Their local files still showed
the earlier pause. When Python finished, the controller requested the free
slot for Rust. The records distinguish the request from the first actual call.

- For each series, match the stop, approval and attempt IDs to the current
  queue and slot use. Report local state and the reason for waiting separately.
  An old “running” entry without current process evidence does not prove a
  slot is active (B2-13, B2-19).
- Test two changes. Go moved from 004 to 005 in the same series. Rust took
  a slot after another series finished. Measure time to request and to first
  call separately. Issue a new stop between them and check that no further
  work starts. If approval or slot use is unclear, first establish who may
  use the slot (B2-07).

#### B2-24 · Return to the affected task after a failure

Go 004 failed validation with all 62 tasks checked off. The local controller
reopened T006, restored the previous statistics and kept verified earlier work.
The handoff succeeded after the fix.

- In a test copy, interrupt the change between two writes. On resume, check
  the task list, phase, working files, statistics and earlier failure report
  against the same attempt. Block handoff if records disagree. Keep unrelated
  changes intact.
- Check the change from 62 to 61 completed tasks and back to 62. Repeat the
  failed case and affected checks. Count one handoff only after confirmation.
  Record results for the local controller and the unmodified preset separately
  (B2-11, B2-18, B2-20).

#### B2-25 · From renewal to actual use

The local review stores new receipts separately from the original result.
B2-22 covers timely renewal. Also check actual use at the next start and
at completion.

- Use IDs and checksums to link the original, new receipt, reviewed version,
  attempt and previous step. Show which receipt the next step checked.
  Report “renewed” and “used” separately.
- In the test copy, let the original expire. Test a complete new chain, a
  missing link and a receipt from another attempt. Interrupt renewal after
  the first step. After approval, verify existing results again and run only
  the outstanding checks. Keep old and new chains separate. If the link is
  unclear, block only dependent steps (B2-07, B2-21).

#### B2-26 · Prepare packages for the entire series

Rust 004 stopped at T005 even though the early form trial had succeeded.
The full offline check failed on a missing package, `bumpalo 3.20.4`.
Distinguish the needs of the current target from the package set for all
agreed platforms (B2-04, B2-09, B2-16).

- **Before starting.** For each feature, platform and processor architecture,
  list direct packages and the packages they depend on. Include selected
  options and tools for builds, tests and documentation. Record fixed versions,
  approved sources, checksums, licences and the security review status.
  Flag dependencies that are still unknown.
- **Offline test.** Prepare the packages in a clean copy with the same access
  rights and paths as the run. Prevent access to the network and private
  package stores. Check separately whether the full package list is available
  and whether each target can be built and tested with it. Identify any
  missing native checks on other platforms.
- **Failure test.** In a disposable copy only, remove an indirect package
  needed by a later step. The initial check should name the package, version,
  target and first affected step. Also test a wrong checksum. Restore the
  verified version and repeat the check. Compare the package list again after
  a pause or a change of working copy. Block only dependent steps if any gaps
  remain. Independent series may continue within the slot limit.

#### B2-27 · Check the source checkout and the package separately

In C# 005, both language versions of the README linked to `bin/`. The local
directory contained 53 files. Git ignored all 53. The documentation check
reported `missing directory: bin`. B2-10 covers how paths are written and
resolved. Here the question is which files readers can access.

- Check the same guide in a fresh checkout and in the unpacked delivery.
  Compare an available directory, an empty one, one generated only locally
  and a missing target. Report the source file, link target, review scope
  and reason for rejection before handoff.
- Link the source guide to available startup instructions. Explain how the
  package directory is created. Check package links and expected files in
  the delivered version. Remove a required file in a test copy. The package
  check must detect the gap even if the directory exists.

#### B2-28 · Detect circular evidence before handoff

In Swift 002, the review covered `plan.md`. The plan linked to
`autonomous-run-state.json`, the run state of that same review. B2-15
identifies the applicable revision. Even a current revision can refer back
to its own review. B2-10 still covers path resolution.

- In both language versions of the draft, test a direct link to the review
  itself and an indirect link through the plan to its own run state.
  Show the chain of references and block the affected handoff. Ordinary
  navigation links between two handbook pages are allowed.
- Describe the run state in the plan as text. Support the claim with
  independent evidence for the same attempt. Check the corrected version
  and verify that deliberately restoring the circular reference triggers
  the check again. Keep the earlier failed attempt.

#### B2-29 · Verify which program options took effect

For Go 005 (PS-01), the execution record showed `pwsh -NoLogo -NoProfile -NonInteractive`. The check looked for the text `pwsh -NoProfile`.
The completion report blocked handoff, but the controller later showed
`Completed`. Check the evidence for the same attempt before handoff.

- Compare the program that ran and its individual arguments with the approved
  rules for that tool. Accept a different order only if meaning and scope stay
  the same. Link the start and result to the attempt ID. Record only necessary,
  sanitized details.
- Test two permitted orders. Also test a missing option, an option inside a
  script argument and a text reference alone. None of these negative cases
  may count as running with the option. If an exact command is required,
  check it unchanged. Record which evidence clears an earlier block. See B2-25.

#### B2-30 · Read state files during updates

The Rust state file briefly disappeared during an update. After recovery,
the queue read the state again. Test this case alongside the queue order
in B2-23.

- Write the complete new version to a temporary file in the same directory
  and replace the old file in one step. Simulate a brief gap during a read.
  Limit both the number of retries and the total wait time. Unknown state
  must never count as a free slot.
- Before starting, check the current attempt, stop request (B2-12), running
  processes and free slots under the same lock. Let two controllers try to
  fill one slot at the same time. With valid state and one available slot,
  exactly one start must occur. A stop request or persistently missing,
  damaged or stale data must prevent any unsafe start. Log the reason and
  wait time. Keep independent running series active.

#### B2-31 · Detect outdated program versions

In Swift 003, analysis (I1) found that an early copy could become outdated
after another build. A build creates the executable program. The revised
plan runs focused tests directly on that output. Only T043 copies the
verified version. This finding does not show that an old copy was delivered.

- Extend B2-04 and B2-08 to cover the actual launch path. For the same
  attempt, compare the checksum of the tested build output with those of
  the packaged copy and the file launched by the startup instructions.
- In a test copy, leave an old file with the same name after a new build.
  The check must report the mismatch and block handoff. Place the verified
  version in an empty target directory. Repeat the comparison and follow
  the startup instructions again.

- Check the delivered acceptance package too. Compare each expected
  file's path, content and required permissions. In a test copy, remove
  execute permission or a required file. Detect this before launch. In B2,
  318 files matched. The 36/36 calls in PowerShell 7 and Bash (six
  packages, two shells, three cases) used a redirected `HOME`. They
  showed that the programs worked in that setup. B2-40 checks separately
  whether each guide alone leads to the correct package. List local tool
  dependencies. Test the dialogue and form separately
  (see [acceptance](acceptance.md)).

#### B2-32 · Assess existing broken links

In Rust 005, 36 existing links did not resolve locally at first. The review
found 31 targets in Level 0. Four template links depend on the output
location. One Copilot link remained broken locally. Matches in seven log
lines were assessed separately. Four other links to the practice folder
worked only in the package (B2-27). The recheck passed after the three
verified files were added to the source checkout.

- Extend B2-10, B2-15 and B2-27. Check the saved starting point and the
  current version with the same rules for each checkout and package.
  Record source and target. Separate new, existing and fixed issues from
  log-only matches. If the starting point is missing, mark the origin
  as unknown.
- Test an old broken link on the required startup path and a newly broken
  link. Both must block handoff. A path mentioned only in a log is not a
  link. For issues outside the agreed scope, record the scope, risk, owner
  and review date. Age alone never justifies an exception. Recheck repaired
  links.

#### B2-33 · Show task progress during implementation

For Swift 003 at 17:52 CET on 31 December 2026, `tasks.md` showed 26 of
60 tasks checked off. The count in `autonomous-run-state.json` was still
0 of 60. Later both sources showed 60 of 60. A check at the end alone
could have missed the difference during implementation.

**Example of the B2-19 detailed view · Swift 004 on 31 December 2026**

| Time (CET) | Phase | Task list (`tasks.md`) | Saved count (`autonomous-run-state.json`) |
|---|---|---|---|
| 19:33 | Implementation | 55/78 | 0/78 |
| 19:39 | Implementation | 63/78 | 0/78 |
| 19:43 | Implementation | 76/78 | 0/78 |
| 19:46 | Validation | 78/78 | 78/78 |

The saved count stayed at its 19:03 value during implementation.
Validation began at 19:44:18. At 19:46 all tasks were complete (100 %).
Handoff was still pending, so overall progress remained at 28 of 30
confirmed features (93.3 %). The handbook was waiting for handoff.

- Extend B2-19 for `speckit.autonomous-status` and
  `speckit.parallel-autonomous-status`. Assess whether the running job
  should update the count regularly or the status command can read the
  current list directly. Both status commands must remain read-only.
- Match both sources to the same series, feature and attempt. If they
  differ, show both counts with their sources and timestamps. If the list
  clearly belongs to the attempt and stays stable during the read, show
  its count as provisional progress. If it is missing, changing or from
  another attempt, mark current progress as unknown. Never assume zero
  or select the higher count without checking it.
- In both serial and parallel runs, compare 26/60 with 0/60, then 26/60
  with 26/60. Reopen a task and check that progress drops to 25/60.
  Test a list from an earlier attempt after a restart and 60/60 without
  a confirmed handoff. None of these cases may increase the number of
  confirmed features.

#### B2-34 · Duration and autonomy in the final report

In B2, work continued after a stop request until all series paused. A free
or reserved slot did not prove that work had started. Extend the
[attempt table](run-report-template.md) and B2-19, B2-23 and B2-33.
Record the source, start, end and time zone for each attempt.

- **Autonomous Run Governance** records the duration of each series (each
  language in B2), feature and Spec Kit phase. List fixes, retries, rechecks,
  documentation and PDF creation separately. Count each time interval once.
  Retries do not increase the number of completed features. Record the count
  and reasons for manual interventions separately from approvals and requested
  stops or restarts.
- **Parallel Autonomous Run Governance** measures how long ready series wait
  for a free slot. Keep waits for earlier steps separate. Divide occupied
  slot time by available slot time outside full pauses. Count each minute
  once per slot and allow for changes in capacity.
- **Project Statistics Governance** measures total elapsed time from the
  start command to the last confirmed technical handoff of all features
  (30/30 in B2). Count parallel intervals once. For net duration, subtract
  only full pauses from the last series stopping to the first actual restart.
  Merge overlapping pauses. Report preparation, personal acceptance and
  cleanup separately. Net duration still includes waiting.
- Estimate time saved for the same work. Add comparable execution times
  across series without slot waits and subtract the matching parallel
  duration. For the autonomous share, divide execution time without human
  intervention by total execution time. Sum both across series and exclude
  waits. Report data coverage. If evidence is incomplete, mark the value
  as unknown. Intervention counts alone cannot determine this share.

**Example calculation.** Two series run together for 10 minutes each with
three slots available. A shared pause of 5 minutes gives 15 minutes total,
10 minutes net and 20 of 30 slot minutes used (66.7%). The serial estimate
is 20 minutes, so the estimated saving is 10 minutes. Without intervention
data, the autonomous share remains unknown.

**Measurement limits in B2.** Use the first recorded worker start
(`WorkerStarted`) for both resumes. In Go, the model phase began 7.518
seconds later. Both timestamps were available for 88/90 attempts and
338/346 phases. If the end is missing, label time up to the last observed
activity as a lower bound or leave duration unknown. Calculate before
rounding. Compare summed occupied time with the time when at least one
series was working. The estimated 54.8% saving says nothing about the
share of autonomous work.

#### B2-35 · Clear completion records after a recheck

The Swift 005 interim report still shows `Blocked` at 71/74 tasks for
the first attempt. The second reused seven verified phases and reached
74/74 tasks. The previous controller and the first Rust failure remained
available as historical evidence.

- Extend B2-13, B2-21 and B2-33 with a completion index. Match each series
  and feature to exactly one valid handoff. Link the request, attempt,
  predecessor, working copy, checksums, documentation check and independent
  receipt. Explain which phases were reused and recheck their inputs.
- Test old “running” or “blocked” entries alongside a confirmed later
  result. Neither the latest timestamp nor a full task list is sufficient.
  Mark missing links or conflicting valid results as unresolved. Keep
  earlier reports unchanged. Count 30 handoffs across 90 attempts once
  per feature. Document controller fixes and limits on claims of autonomy.

#### B2-36 · Terminal display, output data and cancellation

In Swift 004 ten different data streams produced the same screen content.
In Swift 005 direct PowerShell redirection lost a blank line (637 instead
of 638 bytes). Capturing the whole shell process preserved all 638 bytes.

- Define whether the test requires matching screen content, text or exact
  bytes. Test the capture method with blank lines and line endings first.
  Compare standard output, error output and exit code separately. Avoid
  text conversions that hide differences in a byte comparison.
- In both shells, press Ctrl+C before submitting input and run another
  command in the same session. Compare terminal settings before and after.
  Use `stty -a` for both readings. On macOS, `pendin` reports the
  terminal flag `PENDIN` for redisplaying pending input. In Swift 005,
  Bash changed from `-pendin` (off) to `pendin` (on) in all four cases.
  The setting stayed unchanged in all four PowerShell cases. Repeat the
  comparison in fresh sessions. Record any change, visible input and how
  the next line is processed in each shell. The cause remains open.
  Keep specific key sequences in the runbook (B2-02, B2-20).

#### B2-37 · Scanner findings in bundled runtimes

Gitleaks flagged two locations in `java.security` in each of three Java
runtimes. Each complete file matched the checked JDK template. Lines 994
and 1021 contained public limits for TLS and QUIC. This assessment applies
only to the checked version.

- Map each finding to its package copy, version and checksum. Record the
  source of the trusted reference, the reason for the decision and the
  responsible reviewer for each finding. Omit sensitive content.
- In a test copy, change a file while keeping its name and the location of
  the finding. The old decision must no longer apply. Keep the check open
  if the reference is missing or a finding is unresolved. Avoid blanket
  exceptions for files, directories or scanner rules.

#### B2-38 · Verify the package path inside the checking process

When renewing Rust 004, the default directory used by Cargo lacked
`bumpalo 3.20.4`. Cargo exited with code 101. The prepared cache was
complete. With the correct path, the independent check resolved all
189 external packages in `Cargo.lock` offline.

- Extend B2-26 and B2-22. For each recheck, verify which cache the checking
  process actually reads. Compare its origin, versions and checksums with
  the approved list. Record evidence without private paths. Distinguish
  successful package resolution from a successful build.
- **Countercheck.** Prepare two directories in an isolated copy. Leave one
  indirect dependency out of the default directory. Select it deliberately.
  The check must report the error without using the network or a private
  fallback cache. Select the complete cache in the same context, recheck
  and keep both results. Dependent steps wait for a valid confirmation.

#### B2-39 · Investigate an empty inventory of executable files

In Rust 004 the scan of the three executables found no components.
Independent review stopped the handoff. A supplementary software bill
of materials (SBOM) in CycloneDX format linked the three files to two local
packages and 162 external macOS packages. These included build and test
dependencies. All three executables matched byte for byte in the build
output, archive and acceptance package. Rust 004 and 005 then passed.

- Compare the scan with the package list and target dependencies. Use
  checksums to connect it to the checked output (B2-31). Distinguish
  build and test dependencies from components proven to be in the program.
  The exact selection made by the linker, which combines program parts,
  remained unknown here.
- **Countercheck.** Test a program with known dependencies and an empty
  scan. Hold the handoff until independent review resolves the gap. Keep
  the empty scan alongside the supplement. Replace one executable in a
  test copy. The previous mapping must no longer apply. Also test a
  verified case with no external dependencies.

#### B2-40 · Starting from the handbook without a prepared test environment

During B2 acceptance, the C# PowerShell instructions looked for
`$HOME/CalcCSharp`. The package was under `Abnahme/CalcCSharp` in the
report folder. `Set-Location` failed before the first calculation.
The setup in B2-31 had hidden the wrong path.

- Test the final PDF and `QuickStart.md` independently in German and
  English. Use a fresh session without a profile for each test, once
  from the real home folder and once from an unrelated folder. Leave
  `HOME` unchanged. Follow only the steps visible in that document,
  first in PowerShell 7 and separately in Bash. The test script must
  not preset variables, use extra startup files or silently change folders.
- Give the target device, prerequisites, target folder and expected output.
  Keep personal paths in private local editions only. For each attempt,
  record document version, language, platform, shell, starting folder,
  actual folder, file launched, output and exit code. Compare the file
  with the tested package (B2-31).
- In an isolated test copy, leave the target folder missing. Put a test
  program with the same name in the starting folder that logs any launch.
  The instructions must clearly report the missing folder and stop before
  launch. Verify that no program ran. Block the affected handoff on any
  mismatch until a recheck passes.

The corrected B2 QuickStarts passed 24/24 launches on macOS (six
packages, two shells, two starting folders). `1 divide 2` returned `0.5`.
For Java the test added the calculation after the startup block.
The startup lines in both languages were compared with the PDF text.
That measurement did not cover standalone PDF launches or a missing folder.

**C# recheck for B2-40 and B2-45 through B2-47.** On macOS, 16/16 starts
with help and `1 divide 2` passed using text from the PDF and QuickStart
(German and English, PowerShell 7 and Bash 5, two starting folders each).
Both formats include all 53 verified file paths and SHA-256 checksums.
No substitute program launched in eight isolated trials with a missing target.
`6 divide 0` produced `zero` on the error stream and code 2 with no result.
`6 divide 2` gave `3` and code 0. These codes apply to this package.

**Recheck for Java, Rust, Go, Python and Swift.** All 80 macOS starts,
including errors and recovery, passed for the same combinations of format,
language, shell and starting folder. Another 40 trials tested only the first
block with a missing target. Bash explains the stop and skips the Python
check if the target is missing. PowerShell reports the missing path. Run
the program block only after confirming the folder and seeing an explicit
`OK`. Copying from a PDF viewer and assistive technology remain untested.

### Repeating the stop and resume exercise

The first stop request reached the controller within 92 ms. Swift reached
the guard before validation about 31 minutes later. Overall status was
`Failed`. A historical documentation check blocked resume. Later a state
file was briefly unreadable. The cause remains open. These checks complement
[startup and safe resume](README.md#startup-and-safe-resume).

1. **Before the signal.** Thorsten decides separately when to stop and resume.
   Record the responsible controller, current campaign, attempt, phase, last
   confirmed step and next allowed action per language. Include queued retries,
   reserved slots and previous partial campaigns.
2. **At the stop.** Record timestamps with time zone for the request, receipt by
   each controller, last action and safe boundary per series. Investigate every
   step started after the signal. Keep all dispatch routes closed until approval,
   including across a restart. Confirm that writes have ceased.
3. **Preserve and verify.** Keep state in durable storage separate from the report.
   Inventory the stop marker, requests, queues, versions, tasks, working copies
   including uncommitted changes, required ignored raw reports, original binaries
   and receipts. Exclude credentials. Verify a separate restored copy against
   the SHA-256 inventory. Preserve originals. Simulate a missing file only in
   the test copy (B2-04, B2-08 through B2-10). Report file comparison,
   running from the copy and recovery after a system restart separately.
   B2 checked contents and permission bits on the same drive. Running from
   the copy, a system restart and extended access rights remain untested.
4. **After explicit approval.** Start with read-only checks and retain only valid
   steps. Identify the smallest affected phase and its dependencies if anything
   differs. Before the first invocation check that the stop belongs to the
   authorized campaign and no newer stop exists. A new stop during resume takes
   precedence. Record approval and its binding to the verified state.
   Independent series may proceed once occupancy is known. Account for
   occupied, reserved and free slots together. Requeue eligible work by priority.
   A repeated resume must not start a second attempt (B2-07).
5. **Verify success.** Record approval, eligibility, first actual invocation and
   the next confirmed handoff separately for each series. Expect no restart for
   completed series. Measure pause, verification and capacity waits separately.
   In the [retrospective](run-report-template.md), distinguish the unmodified
   preset, locally corrected controller and manual interventions. Keep replays
   separate from personal acceptance. Retain all resources until a separate
   cleanup request.

## Quellen / Sources

- [SwiftTUI 0.27.0 · AGENTS.md](https://github.com/SwiftTUI/swift-tui/blob/0.27.0/AGENTS.md)
- [SwiftTUI 0.27.0 · Accessibility](https://github.com/SwiftTUI/swift-tui/blob/0.27.0/docs/ACCESSIBILITY.md)
- [SwiftTUI 0.27.0 · RunLoopTestHarness](https://github.com/SwiftTUI/swift-tui/blob/0.27.0/Sources/SwiftTUITestSupport/RunLoopTestHarness.swift)
