# TUI-Frameworks für A und B / TUI frameworks for A and B

## Deutsch

Für neue C#-Terminaloberflächen der Rechner in A und B ist **Terminal.Gui v2** die verbindliche Wahl. Für die anderen fünf Sprachen sind die folgenden Frameworks Empfehlungen für [Feature 4](intakes/cli-04-tui.md). Die Auswahl beruht auf der Projektdokumentation. Ein Funktionsnachweis entsteht erst im jeweiligen Feldtest.

| Sprache | Framework und Quelle | Umsetzung des Formulars | Wichtige Gegenprobe |
|---|---|---|---|
| C# | [Terminal.Gui v2](https://www.nuget.org/packages/Terminal.Gui) | Zwei `TextField`-Felder, `OptionSelector`, `Button` und Status als `Label`. Siehe [Steuerelemente](https://tui-cs.github.io/Terminal.Gui/docs/views). | Stabile Version aus der Reihe 2.x wählen. Fokus und Tastatur auch außerhalb der simulierten Eingabe prüfen. |
| Go | [tview](https://pkg.go.dev/github.com/rivo/tview) | `Form` mit `InputField`, `DropDown` und `Button`, eigener Statusbereich. | Nach einem Auswahlwechsel den tatsächlich berechneten Operator und die Fokusfolge prüfen. |
| Java | [Lanterna](https://github.com/mabe02/lanterna) | [GUI2](https://github.com/mabe02/lanterna/blob/master/docs/tutorial/Tutorial04.md) mit `TextBox`, `ComboBox` und `Button`. | Im echten Terminal testen. Ein separates Grafikfenster zählt nicht. Lizenzangaben des [Maven-Artefakts](https://central.sonatype.com/artifact/com.googlecode.lanterna/lanterna) prüfen. |
| Python | [Textual](https://textual.textualize.io/widgets/) | `Input`, `Select`, `Button` und `Static` für den Status. | Mit [Pilot](https://textual.textualize.io/guide/testing/) Tastendrücke automatisieren und das Layout im Zielterminal prüfen. |
| Rust | [Ratatui mit Crossterm](https://docs.rs/ratatui/latest/ratatui/) | Eingabefelder und Fokus explizit modellieren. Die App verwaltet den Zustand, Ratatui zeichnet ihn. Siehe [Texteingabe](https://ratatui.rs/examples/apps/user_input/). | Mehr Eigenarbeit bei Eingabe, Cursor und Fokus einplanen. Den Terminalmodus bei Abbruch prüfen. |
| Swift | **[SwiftTUI](https://github.com/SwiftTUI/swift-tui) bevorzugt** | Zwei Eingabefelder, Auswahl der Rechenart, Schaltfläche und Statusanzeige. | Prüfe im Zielterminal die Fokusfolge und die Korrektur des zweiten Werts nach einer Division durch null. |

SwiftTUI bleibt für Swift in A und B die erste Wahl. Prüfe vor dem Lauf
[die Paketversion auf dem Zielsystem](#swift-b2-de).

Für macOS und Linux/Ubuntu kommt [TUIkit](https://tuikit.dev/) als Alternative
infrage. Die native Windows-Unterstützung ist ungeklärt. Begründe die Wahl
im Auftrag und prüfe das Paket vor dem Lauf. Wechsle bei Problemen mit
SwiftTUI nicht automatisch zu TUIkit.

<a id="swift-b2-de"></a>

### B2 · Swift-Formular und Barrierefreiheit prüfen

**Paket für Feature 004 prüfen.** Das [Paketmanifest von SwiftTUI 0.27.0](https://github.com/SwiftTUI/swift-tui/blob/72e35cd327eaf4a17ca301a82f07cdb1e55dd1c5/Package.swift#L76-L85)
nennt als Mindestversionen macOS 15 und iOS 18. Die folgenden Angaben beziehen
sich auf die automatischen Prüfungen des Frameworks. Prüfe den Rechner separat
im Projektordner mit seiner eigenen `Package.swift` und der festgelegten Abhängigkeit.

- **macOS** · Verwende die Vorgaben des Manifests ohne zusätzlichen Schalter.
- **Windows** · Der [Windows-Workflow](https://github.com/SwiftTUI/swift-tui/blob/72e35cd327eaf4a17ca301a82f07cdb1e55dd1c5/.github/workflows/windows-build.yml#L125-L145)
  baut nativ mit Swift 6.4.3 ohne `DISABLE_EXPLICIT_PLATFORMS`. Er verwendet
  `swift build` und für seine Testpakete `swift build --build-tests -Xlinker /STACK:16777216`.
  Baue den Rechner in [PowerShell 7 gemäß PS-01](shell-examples.md) mit
  `$build = Start-Process -FilePath swift -ArgumentList 'build' -NoNewWindow -Wait -PassThru -ErrorAction Stop`.
  Prüfe `$build.ExitCode`. Fahre nur bei 0 fort.
- **Linux/Ubuntu** · Der [Linux-Workflow](https://github.com/SwiftTUI/swift-tui/blob/72e35cd327eaf4a17ca301a82f07cdb1e55dd1c5/.github/workflows/run-tests-linux.yml#L153-L158)
  setzt `DISABLE_EXPLICIT_PLATFORMS=1`. Dadurch lässt das Manifest die
  Plattformliste weg. Verwende in Bash für den Projektbau
  `DISABLE_EXPLICIT_PLATFORMS=1 swift build` und für Tests
  `DISABLE_EXPLICIT_PLATFORMS=1 swift test`. Der Wert gilt jeweils nur für diesen Aufruf.

Halte je System Swift-Version, Schalter, Ergebnis des Builds und Bedienprüfung
im [Laufbericht](run-report-template.md) getrennt fest. Ubuntu unter WSL2 zählt
als Linux-Test. Ohne eigenen nativen Windows-Lauf bleibt Windows ungeprüft.

Prüfe vorab im Testziel, ob die Testschnittstelle
`@_spi(Testing)` verfügbar ist. Sie kann sich zwischen Versionen ändern.
Fehlt ein Prüfweg, dokumentiere Ursache und offene Prüfung im
[Laufbericht](run-report-template.md). Übernimm kein Ergebnis einer anderen Version.

1. **Formular automatisiert bedienen.** Lade das tatsächliche Formular in den
   [RunLoopTestHarness](https://github.com/SwiftTUI/swift-tui/blob/0.27.0/Sources/SwiftTUITestSupport/RunLoopTestHarness.swift)
   aus `SwiftTUITestSupport`. Sende Tasten mit `press`, füge eine Zahl mit
   `paste` ein und prüfe die Anzeige über `lines` oder `frame`. Nutze die
   virtuelle Uhr statt fester Wartezeiten. Prüfe Tab in beiden Richtungen,
   Pfeiltasten und Enter. Rechne `6 ÷ 2 = 3`, ändere nur die zweite Zahl auf
   `0` und rechne erneut. Der Fehler ersetzt das Ergebnis. Der Fokus liegt
   im zweiten Feld. Korrigiere dort auf `2` und erwarte wieder `3`.
2. **Größe und Zustand.** Wechsle mit `resize` von 80×24 auf 40×24 Zeichen,
   dann unter die Mindestgröße und zurück auf 80×24. Prüfe den Wechsel von
   zwei Spalten zu einer, die Tastenhilfe, den Größenhinweis mit Esc und den
   Erhalt beider Werte und der Rechenart. Prüfe F2 und Esc gemäß
   [Abnahme](intakes/cli-04-tui.md#abnahme). Beende die Testumgebung mit `shutdown()`.
3. **Lesereihenfolge.** Vergleiche für Erfolg, Fehler und Korrektur die
   zugänglichen Namen, Werte, Auswahl und Status mit dem Formular. Nutze
   `renderLinearAccessibilityOutput(_:)` für die Textfolge aus dem semantischen
   Abbild der Bedienelemente, sofern verfügbar. Die Meldung muss zum zweiten
   Feld passen und nach der Korrektur verschwinden. Prüfe den Fokus über
   echte Eingabeereignisse getrennt vom Abbild.
4. **Gebautes Paket im Terminal.** Wiederhole die Folge mit Tastatur und
   prüfe die Rückkehr zur Shell. Erprobe zusätzlich den
   [integrierten Lesemodus](https://github.com/SwiftTUI/swift-tui/blob/0.27.0/docs/ACCESSIBILITY.md)
   über `--reader`, F12 oder `SWIFTTUI_READER=1`. Halte den verwendeten Weg fest.
   Dokumentiere VoiceOver und Braille jeweils separat mit Gerät oder Software,
   Aufgabe und Beobachtung oder dem Grund für die fehlende Prüfung.
   Automatische Prüfungen und Lesemodus belegen allein keine WCAG-Konformität.

### C#-Formular wie in Feldtest A

Für `calc-tui` in A und B sind die Steuerelemente der C#-Zeile verbindlich.
Die beiden Eingabefelder, die Auswahl mit allen vier Rechenarten und die
Schaltfläche müssen selbst den Tastaturfokus erhalten. So kannst du sehen,
wo deine nächste Eingabe ankommt. Verwende `Label` für Beschriftungen,
Hilfe und Status. Ein aus Textzeilen nachgebildetes Formular erfüllt
diese Vorgabe auch mit installiertem Terminal.Gui nicht.

### Vor dem Lauf

1. Prüfe je Sprachpfad das Zielterminal, die native Toolchain, ein kompatibles Paket und die Lizenz. Binde exakte Version, Quelle und Integritätsnachweis im Projekt und im [Auftrag](maintainer-order-template.md). Verwende eine feste Revision, falls ein geprüftes Paket nur als Quellstand vorliegt. Ein beweglicher Branch genügt nicht.
2. Prüfe im isolierten Aufbau, dass sich die Abhängigkeiten über die vorgesehenen Quellen reproduzierbar auflösen lassen. Halte den Rechenkern, die CLI und den Dialog frei von TUI-Abhängigkeiten. Dokumentiere neue Abhängigkeiten im Projekt-Audit. Bei fehlender Unterstützung den betroffenen Pfad als blockiert melden. Keine automatische Umstellung auf ein anderes Framework oder einen Dialog.
3. Belege die drei Bedienwege getrennt. Simulierte Tests helfen bei der Fehlersuche. Für Aussagen zu Tastatur, sichtbarem Fokus und Hilfsmitteln zählt der tatsächlich geprüfte Umfang. Die Web-Szenarien C und D brauchen kein TUI-Framework.

## English

**Terminal.Gui v2** is required for new C# calculator TUIs in A and B. The other five frameworks are recommendations for [feature 4](intakes/cli-04-tui.md). The sources linked above document capabilities. Each language needs its own field test.

| Language | Framework | Form design | Key check |
|---|---|---|---|
| C# | Terminal.Gui v2 | Two `TextField` controls, `OptionSelector`, `Button` and a status `Label`. | Pick a stable 2.x release. Test keyboard and focus beyond simulated input. |
| Go | tview | `Form` with `InputField`, `DropDown`, `Button` and a separate status area. | Check the actual operation and focus order after a selection change. |
| Java | Lanterna | GUI2 with `TextBox`, `ComboBox` and `Button`. | Test in a real terminal. A separate graphics window does not qualify. Review the Maven artifact licence. |
| Python | Textual | `Input`, `Select`, `Button` and `Static` for status. | Automate keystrokes with Pilot and check layout in the target terminal. |
| Rust | Ratatui with Crossterm | Model input and focus explicitly. The app owns the state and Ratatui draws it. | Allow extra work for input, cursor and focus. Check terminal mode after interruption. |
| Swift | **[SwiftTUI](https://github.com/SwiftTUI/swift-tui) preferred** | Two input fields, an operation selector, a button and a status area. | Check focus order and correction of the second value after division by zero in the target terminal. |

SwiftTUI remains the first choice for Swift in A and B. Before the run,
[check the package version on the target system](#swift-b2-en).

[TUIkit](https://tuikit.dev/) is an alternative for macOS and Linux/Ubuntu.
Native Windows support is unconfirmed. Document the reason for choosing it
in the request and verify the package before the run. Do not switch to TUIkit
automatically if SwiftTUI encounters problems.

<a id="swift-b2-en"></a>

### B2 · Check the Swift form and accessibility

**Check the package for feature 004.** The [SwiftTUI 0.27.0 package manifest](https://github.com/SwiftTUI/swift-tui/blob/72e35cd327eaf4a17ca301a82f07cdb1e55dd1c5/Package.swift#L76-L85)
lists macOS 15 and iOS 18 as minimum versions. The following settings come from
the framework's automated checks. Check the calculator separately in its project
directory with its own `Package.swift` and the pinned dependency.

- **macOS** · Use the manifest defaults without an extra switch.
- **Windows** · The [Windows workflow](https://github.com/SwiftTUI/swift-tui/blob/72e35cd327eaf4a17ca301a82f07cdb1e55dd1c5/.github/workflows/windows-build.yml#L125-L145)
  builds natively with Swift 6.4.3 without `DISABLE_EXPLICIT_PLATFORMS`. It uses
  `swift build` and, for its test bundles, `swift build --build-tests -Xlinker /STACK:16777216`.
  Build the calculator in [PowerShell 7 following PS-01](shell-examples.md) with
  `$build = Start-Process -FilePath swift -ArgumentList 'build' -NoNewWindow -Wait -PassThru -ErrorAction Stop`.
  Check `$build.ExitCode`. Continue only if it is 0.
- **Linux/Ubuntu** · The [Linux workflow](https://github.com/SwiftTUI/swift-tui/blob/72e35cd327eaf4a17ca301a82f07cdb1e55dd1c5/.github/workflows/run-tests-linux.yml#L153-L158)
  sets `DISABLE_EXPLICIT_PLATFORMS=1`. This makes the manifest omit the platform
  list. In Bash use `DISABLE_EXPLICIT_PLATFORMS=1 swift build` to build the project
  and `DISABLE_EXPLICIT_PLATFORMS=1 swift test` to test it. Each setting applies
  only to that command.

Record the Swift version, switches, build result and interaction check separately
for each system in the [run report](run-report-template.md). Ubuntu under WSL2
counts as a Linux test. Windows remains untested until its own native run.

Verify that the test target can use the `@_spi(Testing)` interface.
It can change between versions. If a check is unavailable, record the reason
and outstanding check in the [run report](run-report-template.md). Do not
reuse another version's results.

1. **Automate the form.** Load the actual form into the
   [RunLoopTestHarness](https://github.com/SwiftTUI/swift-tui/blob/0.27.0/Sources/SwiftTUITestSupport/RunLoopTestHarness.swift)
   from `SwiftTUITestSupport`. Send keys with `press`, insert a number with
   `paste` and check `lines` or `frame`. Use the virtual clock instead of fixed
   delays. Check Tab in both directions, arrow keys and Enter. Calculate
   `6 ÷ 2 = 3`, change only the second number to `0` and calculate again.
   The error replaces the result and focus moves to the second field.
   Correct it to `2` there and expect `3` again.
2. **Size and state.** Use `resize` to go from 80×24 to 40×24 cells, below
   the minimum and back to 80×24. Verify the switch from two columns to one,
   key hints, the size notice with Esc and retention of both values and the
   operation. Check F2 and Esc against the [acceptance steps](intakes/cli-04-tui.md#acceptance).
   Close the harness with `shutdown()`.
3. **Reading order.** Compare accessible names, values, selection and status
   with the form on success, error and correction. Where available, use
   `renderLinearAccessibilityOutput(_:)` to read the text sequence from the
   semantic snapshot of the controls. The message must identify the second
   field and disappear after correction. Check focus separately through input events.
4. **Built package in the terminal.** Repeat the sequence with the keyboard
   and check return to the shell. Also try the
   [built-in reader](https://github.com/SwiftTUI/swift-tui/blob/0.27.0/docs/ACCESSIBILITY.md)
   via `--reader`, F12 or `SWIFTTUI_READER=1`. Record the method used. Report
   VoiceOver and Braille separately with device or software, task and observation
   or the reason each was untested. Automated checks and reader mode alone
   cannot establish WCAG conformance.

### C# form based on field test A

The controls in the C# row are required for `calc-tui` in both A and B.
The two input fields, the selector showing all four operations and the
button must each receive keyboard focus. This lets you see where your next
input will go. Use `Label` for captions, help and status. A form simulated
with text rows does not meet this requirement even with Terminal.Gui installed.

### Before the run

1. Check the target terminal, native toolchain, compatible package and licence per track. Pin the version, source and integrity evidence in the project and [request](maintainer-order-template.md). If reviewed source is the only option, pin an exact revision. A moving branch is insufficient.
2. Verify reproducible dependency resolution from the intended sources in isolation. Keep the core, CLI and dialogue free of TUI dependencies. Update the project's dependency audit. Report an unsupported track as blocked. Do not silently substitute another framework or a dialogue.
3. Record the three interaction modes separately. Simulated tests help diagnose issues. Limit keyboard, visible focus and assistive technology claims to observed behaviour. Web scenarios C and D require no TUI framework.
