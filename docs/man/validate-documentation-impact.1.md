# validate-documentation-impact(1)

## Name

`validate-documentation-impact` - prüft Evidence für
Dokumentationsauswirkungen / validates Documentation Impact evidence

## Synopsis

```bash
bash scripts/validate-documentation-impact.sh --evidence FILE
```

```powershell
pwsh -NoProfile -File scripts/validate-documentation-impact.ps1 -Evidence FILE
```

## Git-Prüfung / Git validation

Im Quellstamm mit Git und Python 3 zuerst das Inventar erstellen.
Nach dem Commit von `.github/documentation-impact.json` den Aufruf ohne
Inventarschalter wiederholen. Basis und Ziel sind vollständige Commit-IDs.
Die Option für die Nachweisdatei erwartet hier einen Pfad im Repository.
Siehe [Anleitung](../documentation-governance.md).

*From the source root, inventory the diff with Git and Python 3. Commit
the 1.2 evidence and repeat without the inventory switch. Supply full
commit IDs and use repository-relative paths for evidence in Git mode.*

```powershell
pwsh -NoProfile -File scripts/validate-documentation-impact.ps1 -Base (git rev-parse origin/main) -Head (git rev-parse HEAD) -Inventory
```

```bash
bash scripts/validate-documentation-impact.sh --base "$(git rev-parse origin/main)" --head "$(git rev-parse HEAD)" --inventory
```

## Description

Der Validator akzeptiert genau `UpdateRequired`, `NoUpdateRequired`,
`GeneratedUpdate` und `FollowUp`. Er prüft Struktur und Proof-Grenzen, aber
nicht die semantische Wahrheit einer Dokumentationsaussage.

*The validator accepts exactly the four documented decisions. It checks
structure and proof boundaries, not the semantic truth of documentation.*

## Exit Status

- `0`: gültig / valid
- `1`: Evidence ungültig / invalid evidence
- `2`: Aufruf- oder Toolingfehler / usage or tooling error

## Files

`scripts/tests/documentation-impact/fixtures/`
: Portable positive and negative contract fixtures for both test runners.
