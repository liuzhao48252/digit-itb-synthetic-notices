# Can a valid bilingual notice cite a stale paragraph?

Both languages give the same deadline and exception. The English copy cites EN-7 from version 2. The French copy points to FR-5 from version 1. A shape check accepts the notice. The pinned catalog catches the mismatch.

Compare [the mixed notice](examples/v2-mixed-paragraph.json) with [its current counterpart](examples/v2-current.json). Only the French paragraph changes, from FR-5 to FR-8.

## Reproduce the fifteen checks

Use Python 3.9+ from the repository root.

```sh
python3 -m pip install jsonschema==4.26.0
python3 verify.py
```

| Synthetic notice | Structure | Current catalog | Historical catalog |
|---|---|---|---|
| Current v2 | Pass | Pass | Reject |
| Historical v1 | Pass | Reject | Pass |
| Mixed versions | Pass | Reject | Reject |
| Wrong exception | Pass | Reject | Reject |
| Missing English record | Reject | Reject | Reject |

A successful run matches the expected decision in all 15 cells, including the rejections. The historical mode lets you recheck an older record under the version in force at the time.

## Scope

These five invented English and French notices test structured values against a closed catalog. They contain no production data. The exercise does not assess translation quality. The checks run locally and have not been run in the EU ITB service.

## Files

- `examples/`: the five synthetic inputs.
- `schemas/`: JSON Schema Draft 7 shape and current/historical catalog constraints.
- `validation-config/`: synthetic catalog snapshots and proposed ITB configuration.
- `expected-results/matrix.json`: expected pass/fail results, in shape, current, historical order.

## Stage a validation domain in ITB

Copy `validation-config/config.properties` into the domain root and copy the `schemas/` directory alongside it. Schema paths in the configuration are relative to that staged root. Use the target mode for each submitted example. Select and pin catalog versions outside the notice being validated. The raw catalog snapshots are not additional schemas.

[Official ITB JSON validator setup guide](https://www.itb.ec.europa.eu/docs/guides/latest/validatingJSON/)

## License

The original code examples, synthetic data and documentation in this repository are licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE). No endorsement by the European Commission is implied.
