"""Reproduce five notice checks over three modes offline."""
import json
from pathlib import Path
from jsonschema import Draft7Validator

ROOT = Path(__file__).resolve().parent


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def verify():
    matrix = load("expected-results/matrix.json")
    modes = ["shape", "current", "historical"]
    cases = matrix["cases"]
    if matrix["columns"] != modes or len(cases) != 5:
        raise ValueError("expected five cases in shape/current/historical order")
    if set(cases) != {p.stem for p in (ROOT / "examples").glob("*.json")}:
        raise ValueError("examples and matrix rows differ")
    shape = load("schemas/shape.json")
    Draft7Validator.check_schema(shape)
    validators = [Draft7Validator(shape)]
    for name in modes[1:]:
        schema = load(f"schemas/catalog-{name}.json")
        Draft7Validator.check_schema(schema)
        if [entry["const"] for entry in schema["anyOf"]] != load(f"validation-config/catalog-{name}.json"):
            raise ValueError(f"{name} catalog differs from its pinned schema")
        validators.append(Draft7Validator({"allOf": [shape, schema]}))
    print("case                     shape   current   historical")
    for case, expected in cases.items():
        if len(expected) != len(modes) or any(type(v) is not bool for v in expected):
            raise ValueError(f"invalid reference row for {case}")
        instance = load(f"examples/{case}.json")
        results = [validator.is_valid(instance) for validator in validators]
        if results != expected:
            raise ValueError(f"{case}: got {results}, expected {expected}")
        print(f"{case:24}", "   ".join("pass" if ok else "fail" for ok in results))
    print("15/15 outcomes match, including expected rejections.")


if __name__ == "__main__":
    verify()
