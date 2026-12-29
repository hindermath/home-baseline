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
| Swift | [TUIkit](https://github.com/phranck/TUIkit) | `TextField`, `RadioButtonGroup` und `Button` mit Fokussteuerung. | Für macOS und Linux empfohlen. Windows bleibt offen. Eine Linux-Prüfung unter WSL2 belegt keinen nativen Windows-Lauf. |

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
| Swift | TUIkit | `TextField`, `RadioButtonGroup` and `Button` with focus navigation. | Recommended on macOS and Linux. Native Windows support remains open. WSL2 tests cover Linux only. |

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
