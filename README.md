# Five synthetic bilingual notice validation cases

Five invented EN/FR JSON notices demonstrate the difference between shape validation, validation against a pinned current catalog, and intentional replay against a pinned historical catalog. This is a standalone example, not an official European Commission test or a translation-quality assessment. There are no production data in the package.

## Files

- `examples/`: the five synthetic inputs.
- `schemas/`: JSON Schema Draft 7 shape and current/historical catalog constraints.
- `validation-config/`: synthetic catalog snapshots and proposed ITB configuration.
- `expected-results/matrix.json`: expected pass/fail results, in shape, current, historical order.

## Reproduce locally

Use Python 3 and `jsonschema==4.26.0`. From the repository root:

```sh
python3 - <<'PYTHON'
import json
from pathlib import Path
from jsonschema import Draft7Validator
def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))
matrix = load("expected-results/matrix.json")
shape = load("schemas/shape.json")
validators = {"shape": Draft7Validator(shape)}
for mode in ("current", "historical"):
    validators[mode] = Draft7Validator({"allOf": [
        shape, load(f"schemas/catalog-{mode}.json")
    ]})
for case, expected in matrix["cases"].items():
    data = load(f"examples/{case}.json")
    observed = [validators[mode].is_valid(data) for mode in matrix["columns"]]
    assert observed == expected, (case, expected, observed)
    print(case, observed)
PYTHON
```

All fifteen expectations can be checked offline after the dependency is installed. The local check does not claim that the configuration has been run in the EU ITB service.

## Stage a validation domain in ITB

Copy `validation-config/config.properties` into the domain root and copy the `schemas/` directory alongside it. Schema paths in the configuration are relative to that staged root. Use the target mode for each submitted example. Select and pin catalog versions outside the notice being validated. The raw catalog snapshots are not additional schemas.

[Official ITB JSON validator setup guide](https://www.itb.ec.europa.eu/docs/guides/latest/validatingJSON/)

## License

The original code examples, synthetic data and documentation in this repository are licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE). No endorsement by the European Commission is implied.
