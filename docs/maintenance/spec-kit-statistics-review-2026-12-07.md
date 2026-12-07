# Spec-Kit-Statistik: Dezemberprüfung / December review

## Geprüfte Entscheidungen / Reviewed decisions

- **AOC 005 / RAW-01:** gestartet, ausgeführt und Abschluss belegt; **manuell**.
  33/33 Aufgaben, technische Retrospektive, native Produktabnahme auf macOS,
  Linux und Windows, begrenzte VoiceOver-Abnahme sowie Implementierungs-PR 82
  und Archiv-PR 83 bilden gemeinsam die Abschlusskette. Die Retrospektive
  bezeichnet den Implement-Lauf ausdrücklich als manuell. Archivierung und
  Folge-PR zählen nicht zusätzlich. / Started, executed and completion evidenced;
  manual mode is affirmative in the retrospective. Count the implementation,
  acceptance and archive chain as one feature, not multiple PRs.
- **Home Baseline 033:** gestartet, ausgeführt und dokumentarischer Abschluss
  belegt; **autonom seriell**. Sechs Aufgaben, neun hashgeprüfte Phasenergebnisse,
  Die neun Laufzeit-Payloads wurden über das öffentliche Rebinding-Manifest
  durch Umkehr ausschließlich deklarierter Pfad-/Hash-/Markdown-Änderungen
  und der sechs Checkboxen bytegenau rekonstruiert. Manifest und sämtliche
  Payloads sind selbst als öffentliche Belege gebunden.
  Bewertungsdokument, unsignierter Entscheidungsentwurf und terminaler
  `LocalImplementation`-Zustand belegen den begrenzten Bewertungsauftrag.
  Baseline-Übernahme, Laufzeitnachweise und Nachfolger bleiben offen/gesperrt.
  Das Ergebnis ist weder Installation noch Smoke-Test und erteilt keine
  technische Baseline-Freigabe. / The six-task documentary assessment is complete;
  nine routed results are hash checked. This is a substantive assessment, not
  installation or smoke testing. Runtime adoption and successor handoff remain
  open/blocked. Sequential autonomous execution is explicitly bound in the tasks
  and run state; no parallel worker assignment was found for this run.
- **TinyCalc 007:** weiterhin nur gestartet. Aktuelle Spec und Tasks nach
  semantischer Prüfung neu gebunden; alle 60 Implementierungsaufgaben offen,
  keine Implementierungsfreigabe. Planungskorrekturen beweisen keine Ausführung.
  / Repinned current planning proofs retain started-only classification; all
  sixty implementation tasks remain open and implementation authority is withheld.
- **Home Baseline 030:** ausgeführt, Abschluss weiterhin unbelegt. Der aktuelle
  administrative Abschluss erhält `Blocked / Publish`, 171/194 Aufgaben,
  `finalValidation`/`postMergeActions: Pending` und zwölf offene Abnahmegates.
  Aktuelle Spec, Tasks, Zustand und Vermerk sind gebunden; keine historischen
  Laufartefakte wurden geändert. / Administrative closure preserves the explicit
  technical gaps; it does not establish terminal feature completion.

Die vollständigen commit- und SHA-256-gebundenen Quellen stehen im
[Register](../spec-kit-runs/registry.json); die aktuelle
[Prüfliste](../spec-kit-runs/review-queue.md) hält übrige Beleglücken sichtbar.
Unklare Modi bleiben unklar. Ein Merge allein genügt nicht zum Abschluss.

*The register binds full sources to commits and SHA-256 hashes. The generated
review queue retains remaining evidence gaps. Unknown modes remain unknown;
a merge alone never establishes completion.*

## Erhebung und Liefergrenzen / Collection and delivery boundaries

Die gemeinsame Erhebung erfolgt ausschließlich auf GitHub-gehosteter CI.
Lokale GitHub-Lesezugriffe dienen der fachlichen Belegprüfung, nicht als Ersatz
für den CI-Snapshot. Private Einzelquellen bleiben privat; nur validierte
Summen und Berechnungsgrundlagen überschreiten die Veröffentlichungsgrenze.
Alle elf Spalten, öffentlichen Nullzeilen und vier Summenzeilen bleiben erhalten.

*Joint collection runs on GitHub-hosted CI. Local read-only source review is
semantic evidence review, not a replacement snapshot. Only validated private
aggregates cross the boundary. All eleven columns, public zero rows and four
totals remain in place.*

Der private Windows-Prüfjob benötigte vor dem Checkout `core.longpaths=true`,
weil ein öffentlicher historischer Archivpfad Windows MAX_PATH überschreitet.
Die minimale Runnerkorrektur wurde mit der vollständigen nativen Matrix geprüft;
keine historischen Pfade oder Prüfbedingungen wurden abgeschwächt. Ein früher
angesetzter Lauf mit falsch übertragener Registerrevision wurde vor der Erhebung
abgebrochen; nur die tatsächliche, vollständig geprüfte Registerrevision wird
veröffentlicht. Finale PR-/CI-/Merge-/Sync-IDs stehen im Lieferbericht des Chats.

*Windows verification enables Git long paths before checkout. The native matrix
verifies this prerequisite without changing historical paths or weakening checks.
An incorrectly transcribed registry dispatch was cancelled before collection;
only the actual reviewed register is published. Final delivery identifiers are
recorded in the chat closeout, without self-referential evidence commits.*

## Dokumentationsauswirkung / Documentation impact

**GeneratedUpdate**. Owner: Thorsten Hindermann / Statistics Maintainer.
Kanonische Quellen: öffentliches Register, validierter gemeinsamer CI-Snapshot
und sanitisiertes privates Summenobjekt. Renderer:
`update-public-speckit-statistics.*`; abhängiges Ledger:
`render-project-statistics.*`. Zielgruppen: öffentliche Leser und Maintainer;
Leserpfad README → Methodik → Register/Prüfliste. Dokumentklasse: generierte
Statistik und Wartungsnachweis. DE/EN in diesem Nachweis, gepaarte Tabellen und
README-Sprachpartner; Navigation unverändert. Native macOS-Fixtures und
Linux-/macOS-/Windows-CI, Hash-/Summen-/Sprachparität und README-Abgrenzung sind
Liefergates. Textuelle Spalten-/Zeilenüberschriften, Sprachkennzeichnung und
Quellstandsgrenzen bleiben erhalten; keine neue praktische Assistenztechnik-
Abnahme wird aus diesen Strukturprüfungen abgeleitet.

README und Skripte folgen dem Home-Runtime-Manifest; Statistikquellen und dieser
Nachweis sind `sourceOnly`. Home-Sync nach geprüfter Lieferung, keine Level-2-
Verteilung. Neubewertung bei neuen Registerentscheidungen, Quellenformaten,
Sichtbarkeit, Berechnungsregeln, Privatsummen oder Distributionsänderungen.

*GeneratedUpdate: canonical register, joint CI snapshot and sanitized aggregate;
maintainer-owned generated tables, language partners and dependent ledger.
Readers follow README to methodology and evidence. Native tests, exact-head CI,
checksums, arithmetic, language parity and preserved README boundaries gate
delivery. Semantic table headers and language/source-date information remain;
structural checks do not imply a new practical assistive-technology acceptance.
Manifest-bound Home sync follows delivery; no Level-2 distribution. Reevaluate
when evidence, schemas, visibility, calculations, aggregates or distribution change.*
