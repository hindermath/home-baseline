# WebCalc in Szenario C / WebCalc in scenario C

## Deutsch

Für [Feature C3](intakes/web-03-oberflaeche.md) ist die helle WebCalc-Seite aus dem C#-Lauf vom Dezember 2026 die Gestaltungsreferenz, unabhängig von der gewählten Programmiersprache. Die Symbole und die Seitenleiste der WAVE-Prüfung gehören zum Prüfwerkzeug. Szenario D behält seine eigenen Gestaltungsmöglichkeiten.

### Aufbau und Bedienung

| Bereich | Referenz für die Umsetzung |
|---|---|
| Seite | Zentrierte weiße Karte mit feinem Rand, leichtem Schatten, maximal `35rem` Breite und `1.5rem` Eckenradius. Innenabstand `clamp(1.125rem, 5vw, 2.25rem)`. Hintergrund `#edf2f8` mit dezentem Punktraster alle 20 Pixel. Dunkelblaue Systemschrift `#172942`. |
| Kopf | Quadratisches dunkelgrünes Zeichen mit +, −, × und ÷ in zwei Reihen, daneben die Hauptüberschrift „WebCalc“. Das Zeichen ist dekorativ (`aria-hidden="true"`). Darunter „Gib zwei Zahlen ein und wähle eine Rechenart.“ und die englische Zeile mit `lang="en"`. Seitensprache Deutsch. |
| Zahlen | „Erste Zahl“ und „Zweite Zahl“ als sichtbare, zugeordnete Beschriftungen über zwei gleich breiten Feldern mit `1.25rem` Abstand. Bis einschließlich `30rem` Fensterbreite stehen sie untereinander. Beide Felder verweisen über `aria-describedby` auf den Hinweis „Dezimalzahlen mit Komma oder Punkt, etwa 1,5 oder 1.5“ und ihre eigene Fehlermeldung. |
| Rechenart | Native Einfachauswahl mit vier sichtbaren Zeilen (`select size="4"`). Plus (+) ist vorausgewählt, dann folgen Minus (−), Mal (×) und Teilen (÷). Die gewählte Zeile ist fett, mintfarben (`#ddf4eb`) und links markiert. Bei erzwungenen Farben die Systemauswahl verwenden. |
| Aktion und Rückmeldung | „Berechnen“ über die volle Breite, weiß auf `#134d42`. Darunter ein eigener Bereich auf `#edf5f2` mit der zweiten Überschrift „Rechenstatus“. Diese benennt über `aria-labelledby` die Ausgabe mit `role="status"`, `aria-live="polite"` und `aria-atomic="true"`. Starttext „Bereit für deine Eingabe“. |

### Gegenprobe im nächsten Lauf

1. Gehe mit Tab durch beide Felder, Auswahl und Schaltfläche, mit Umschalt+Tab zurück. Prüfe Pfeiltasten und sichtbaren Fokus (blauer Ring `#294bcc`, 4 Pixel breit, 3 Pixel Abstand). Prüfe auch bei Vergrößerung und schmalem Fenster, ob alle Texte lesbar bleiben.
2. Berechne `1 ÷ 2`. Der Status zeigt „Ergebnis 0,5“. Ändere die zweite Zahl auf `0`. Das alte Ergebnis verschwindet. Nach „Berechnen“ steht „Wähle beim Teilen eine Zahl ungleich null.“ am zweiten Feld und im Status. Das Feld trägt `aria-invalid="true"`. Text und Rahmen in `#9c1932` ergänzen den hellroten Statusbereich `#fff1f1`.
3. Korrigiere auf `2` und berechne erneut. Prüfe, dass Fehlertext und Fehlermarkierung verschwinden und das Ergebnis wieder stimmt. Prüfe die tatsächliche Ansage mit einer Vorlesehilfe und die Braille-Ausgabe getrennt. Halte offene Prüfungen im [Laufbericht](run-report-template.md) fest.

### Beobachtung aus dem Feldtest

Der bereitgestellte Bildschirmabzug vom 27. Dezember 2026 zeigt die WAVE-Erweiterung in Microsoft Edge bei leeren Feldern und ausgewähltem Plus. WAVE meldete **0 Fehler, 0 Kontrastfehler, 0 Warnungen und einen AIM Score von 10/10**. Die weiteren Zähler zeigen 5 Merkmale, 4 Strukturelemente und 7 ARIA-Markierungen.

Die Beobachtung gilt nur für diesen Startzustand. Browser- und Erweiterungsversion sind unbekannt. Für Ergebnis, Fehler, Korrektur und die dunkle Darstellung in Safari liegen daraus keine WAVE-Werte vor. Für WCAG 2.2 AA bleiben praktische Prüfungen erforderlich. Bei einer erneuten WAVE-Prüfung je Zustand die eigenen Werte und verfügbaren Versionen protokollieren. Der frühere Punktwert ist keine Freigabebedingung.

## English

For [feature C3](intakes/web-03-oberflaeche.md), use the light WebCalc page from the December 2026 C# run as the design reference in any selected language. The WAVE sidebar and annotations belong to the evaluation tool. Scenario D retains its own design choices.

### Layout and interaction

| Area | Implementation reference |
|---|---|
| Page | Centre a white card with a thin border, soft shadow, maximum width `35rem`, corner radius `1.5rem` and padding `clamp(1.125rem, 5vw, 2.25rem)`. Use a subtle 20-pixel dot grid on `#edf2f8` and navy system text `#172942`. |
| Header | Put a dark green square with +, −, × and ÷ in two rows beside the “WebCalc” main heading. Hide this decorative mark with `aria-hidden="true"`. Set German as the page language. Follow the German instruction with “Enter two numbers and choose an operation.” marked `lang="en"`. |
| Numbers | Associate “Erste Zahl” and “Zweite Zahl” with two equal-width fields below their labels. Leave a `1.25rem` gap and stack the fields at viewport widths up to `30rem`. Link each field to the shared decimal hint (1,5 or 1.5) and its own error using `aria-describedby`. |
| Operation | Use a native single selection with four visible rows (`select size="4"`). Select Plus (+) initially, followed by Minus (−), Mal (×) and Teilen (÷). Use bold text, mint fill (`#ddf4eb`) and a left marker for the selection. Use system selection colours in forced colour mode. |
| Action and feedback | Use a full-width “Berechnen” button, white on `#134d42`. Below it place a `#edf5f2` panel with a level-two “Rechenstatus” heading. Use `aria-labelledby` to name the output from that heading, with `role="status"`, `aria-live="polite"` and `aria-atomic="true"`. Start with “Bereit für deine Eingabe”. |

### Checks for the next run

1. Tab through both fields, the list and the button. Reverse with Shift+Tab. Check arrow keys and visible focus (a 4-pixel `#294bcc` ring with a 3-pixel offset). Check readability under zoom and in a narrow window.
2. Calculate `1 ÷ 2`. Expect “Ergebnis 0,5”. Change the second value to `0`. The previous result clears. After “Berechnen”, expect “Wähle beim Teilen eine Zahl ungleich null.” beside the second field and in the status. The field has `aria-invalid="true"`. Use `#9c1932` text and border with a pale red `#fff1f1` status panel.
3. Correct the value to `2` and recalculate. Check that the error and invalid state clear and the correct result returns. Verify actual screen reader announcements and Braille output separately. Record outstanding checks in the [run report](run-report-template.md).

### Field observation

The supplied screenshot dated 27 December 2026 shows the WAVE extension in Microsoft Edge with empty fields and Plus selected. WAVE reported **0 errors, 0 contrast errors, 0 alerts and an AIM Score of 10/10**. The other counts were 5 features, 4 structural elements and 7 ARIA annotations.

This observation covers only that initial state. The browser and extension versions are unknown. It supplies no WAVE results for success, error, correction or the dark appearance in Safari. Practical tests remain necessary for WCAG 2.2 AA. When repeating WAVE, record fresh results for each state and available versions. The earlier score is no release requirement.
