# ABS-DD: Vier Projekt-Builds auf Mac C / Four project builds on Mac C

Am 5. Dezember 2026 liefen alle vier Release-Builds in der vorhandenen
ABS-DD-Sandbox als nicht privilegierter Benutzer unter Linux/ARM64
(`aarch64`), SDK `11.0.100`. Lokale Image-ID: `9faa59f0483ecc7033a3c5d0748b9f6024a171b0222ccff5be2a9f4691fa8944`.
Das ist kein OCI-Registry-Digest. Der Lauf verwendete temporäre Kopien der
genannten Git-Commits, eine separate NuGet-Konfiguration mit nuget.org und
keine Änderungen an den Quell-Checkouts. TinyPl0 verwendete `--locked-mode`.

Je Solution: `dotnet restore <Solution>`, danach
`dotnet build <Solution> --configuration Release --no-restore`. Das
Restore lief mit `--disable-parallel`. Die SHA-256-Werte binden die
lokalen Einzelprotokolle aus dem gemeinsamen Ordner `Build-Protokolle`.

| Projekt / Project | Quellcommit / Source commit | Solution | Exitcode | Build-Warnungen / Build warnings | Protokoll-SHA-256 / Log SHA-256 |
| --- | --- | --- | --- | ---: | --- |
| TuiVision | `756eedb00bfc99cc9907bf55cd0a74c7bca60ffb` | `TuiVision.sln` | 0 | 0 | `ce5ba84651f07a07c4dce849d0fb2794f896c264004b932bcd9fb98fa6dff66c` |
| TinyPl0 | `51a8637fd5d5da4351652c2f17e143888576f28d` | `TinyPl0.sln` | 0 | 2 | `60c45cf930d949b27bb5fc0ae57851954a6e7086c38c370b8161e7188972dce4` |
| TinyCalc | `100e59c2c895c3b45a58f1c7e1542492b0c09ffe` | `MicroCalc.sln` | 0 | 0 | `d3f3fc872b14f1a3cf77d80bc9fce359ab5b683d06f3f9fbcb03b440d7e659b5` |
| InventarWorkerService | `b5ef3253473d9017847618ca343a13bc6211166b` | `InventarWorkerService.sln` | 0 | 1 | `0f21b1455f9c27632fe3829c6377772d2d58ab2375f67afc5ecdc67b6d6552dd` |

Keine Tests, TUI-Smoke-Checks oder Plattformabnahmen ausgeführt. Der Beleg
gilt für die genannten Commits, das genannte Image, die Plattform und
die dokumentierte Build-Aktion. Er ersetzt weder die Übernahmeentscheidung
in Position 7 noch eine Projektfreigabe. Position 8 bleibt bis zur
bestätigten Übergabe blockiert.

*All four Release builds passed on 5 December 2026 in the existing
unprivileged Linux/ARM64 ABS-DD sandbox with SDK 11.0.100. The table
identifies the exact source commits, solution, exit codes, warning counts
and log hashes. Temporary source copies and an isolated nuget.org-only
configuration were used. TinyPl0 used locked restore. No tests, smoke
checks, platform acceptance or approvals were performed. Position 8
remains blocked until the position 7 handoff is confirmed.*
