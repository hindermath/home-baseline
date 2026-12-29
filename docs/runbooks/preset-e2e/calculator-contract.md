# Rechnervertrag / Calculator contract

## Deutsch

Binde [alle Referenzfälle](calculator-cases.json) vor der Serienfreigabe mit SHA-256
in jedes Lastenheft ein. `args` enthält die Argumente in ihrer genauen Reihenfolge.
Ein leerer Wert unterscheidet sich von einem fehlenden Argument.

- Verwende `[+-]?[0-9]{1,12}([.,][0-9]{1,12})?` für die gesamte Eingabe.
  Keine Leerzeichen, Exponenten oder Tausendertrennzeichen. Rechne exakt.
  Runde nur das Ergebnis auf höchstens zwölf Nachkommastellen, bei einer exakten
  Hälfte von null weg. Entferne Endnullen im Nachkommateil. Schreibe null als `0`.
  Die Eingabegrenze gilt nicht für das Ergebnis.
- Vergleiche Z01–Z13 ohne Gleitkommatoleranz. Die Befehlszeile liefert nur
  die Zahl mit Punkt auf stdout und Code 0. `calc --help` liefert nur Hilfe
  auf stdout und Code 0. Fehler liefern Text auf stderr, leeres stdout und
  einen Fehlercode. HTTP liefert 200 mit `result` oder 400 nur mit `error`.
  Übertrage gültige Zahlen als JSON-Zahlen mit Punkt ohne führendes Plus
  oder über den vereinbarten Textadapter. Prüfe ungültige Rohtexte vor jeder
  Normalisierung. In der lokalisierten Oberfläche darf ein Komma erscheinen.
- E01–E08 und E15 prüfen Eingaben, E09–E12 die Division durch jede Nullform.
  E13–E14 prüfen unbekannte und leere Rechenarten. Bei fester Auswahl belege,
  dass sie unerreichbar sind. E16–E17 prüfen nur die Argumentanzahl der CLI.
  Weise Abgrenzungen je Bedienweg nach. Lösche beim Fehler das Ergebnis,
  behalte gültige Werte und korrigiere nur die falsche Eingabe. Z04 ergibt wieder 3.
- Pro Feature, Sprache und Bedienweg eine Zeile je ID mit Eingabe, Soll, Ist,
  Status und Fundstelle. In der Anleitung die zugehörigen Beispiele praktisch
  prüfen. Fehlende, doppelte, übersprungene oder falsche Fälle sperren den
  Abschluss. Unanwendbare Fälle mit Grund und Ersatzprüfung belegen.

## English

Bind [all reference cases](calculator-cases.json) by SHA-256 in each intake
before series approval. `args` preserves argument order. Empty and absent differ.

- Match the whole input against `[+-]?[0-9]{1,12}([.,][0-9]{1,12})?`.
  Reject whitespace, exponents and grouping separators. Compute exactly.
  Round only the result to at most twelve decimal places, ties away from zero.
  Trim fractional trailing zeros and normalize zero to `0`. Input limits do
  not apply to results.
- Compare Z01–Z13 without floating point tolerance. CLI success prints only
  the number with a decimal point on stdout and exits 0. `calc --help` prints
  only help on stdout and exits 0. Errors use stderr, empty stdout and nonzero
  exit. HTTP returns 200 with `result` or 400 with just `error`. Transport valid
  numbers as JSON numbers with a decimal point and no leading plus or via the
  agreed text adapter. Check invalid raw text before normalization. Localized
  displays may use a comma.
- E01–E08 and E15 check inputs, E09–E12 all zero divisors, E13–E14 unknown
  and empty operations. Show that fixed selectors prevent these choices.
  E16–E17 apply only to CLI argument count. Document boundaries per interface.
  Clear stale results, preserve valid values, correct only the invalid input
  and verify that Z04 yields 3 again.
- Record one row per ID, feature, language and interface with input, expected,
  observed, status and evidence. Exercise the corresponding handbook examples.
  Missing, duplicate, skipped or incorrect cases block completion. Justify
  exclusions with a substitute check.
