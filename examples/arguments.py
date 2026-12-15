"""Conservative offline checks for fictional observe/read calls. No transport."""
import json
import math
import sys
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def scalar(kind, spec, value):
    if kind == "bool":
        if type(value) is not bool:
            raise ValueError("Expected boolean")
    elif kind == "int":
        if type(value) is str and re.fullmatch(r"0|-?[1-9][0-9]*", value):
            value = int(value)
        if type(value) is not int:
            raise ValueError("Expected exact integer")
    elif kind == "float":
        if type(value) not in (int, float) or not -sys.float_info.max <= value <= sys.float_info.max:
            raise ValueError("Expected finite number")
    elif kind == "str":
        if type(value) is int and spec.get("or_id"):
            return value
        if type(value) is not str or len(value) > spec.get("max_length", math.inf):
            raise ValueError("Expected string within limit")
    else:
        raise ValueError("Unknown type")
    if "choices" in spec and value not in spec["choices"]:
        raise ValueError("Unexpected choice")
    if "minimum" in spec and value < spec["minimum"]:
        raise ValueError("Below minimum")
    if "maximum" in spec and value > spec["maximum"]:
        raise ValueError("Above maximum")
    return value


def check(row, arguments):
    """Check static shape only. Keep the original arguments unchanged."""
    if (row["kind"], row["scope"], row["effect"]) != ("command", "observe", "read"):
        raise ValueError("Outside observer subset")
    fields = row["fields"]
    if type(arguments) is not dict or not arguments.keys() <= fields.keys():
        raise ValueError("Expected known arguments")
    for name, spec in fields.items():
        if name not in arguments:
            if "default" not in spec:
                raise ValueError("Missing required argument")
            continue
        value = arguments[name]
        kind = spec["type"]
        if kind in ("list[int]", "list[str]"):
            if type(value) is not list or not spec.get("min_items", 0) <= len(value) <= spec["max_items"]:
                raise ValueError("Expected array within limits")
            normalized = [scalar(kind[5:-1], spec, item) for item in value]
            if spec.get("unique") and len(set(normalized)) != len(value):
                raise ValueError("Duplicate values")
        else:
            scalar(kind, spec, value)


def main():
    entries = json.loads((ROOT / "data/3847335.json").read_text())["entries"]
    rows = {r["name"]: r for r in entries if r["kind"] == "command"}

    subset = [r for r in rows.values() if (r["scope"], r["effect"]) == ("observe", "read")]
    assert len(subset) == 103
    for row in subset:
        # Exercise non-null defaults and fictional values for required inputs.
        args = {}
        for key, spec in row["fields"].items():
            if "default" not in spec:
                args[key] = {"int": 1, "str": "example"}[spec["type"]]
            elif spec["default"] is not None:
                args[key] = spec["default"]
        check(row, args)

    def blocks(page):
        text = (ROOT / "docs" / page).read_text()
        return [json.loads(s) for s in re.findall(r"```json\n(.*?)\n```", text, re.S)]

    examples = blocks("observer.md")
    assert len(examples) == 3
    for call in examples:
        check(rows[call["command"]], call["arguments"])
    nearby, = blocks("events.md")
    check(rows["list_nearby"], nearby)
    check(rows["get_direction"], {"ball_id": "9007199254740993"})
    check(rows["list_overview"], {"ball_ids": list(range(1, 501))})
    check(rows["get_map_info"], {"system": 123})
    for name, args in [
        ("get_direction", {}), ("get_direction", {"ball_id": True}),
        ("get_direction", {"ball_id": 1.0}), ("get_direction", {"item_id": 42}),
        ("list_overview", {"ball_ids": []}), ("list_overview", {"ball_ids": [0]}),
        ("list_overview", {"ball_ids": ["42", 42]}),
        ("list_overview", {"ball_ids": list(range(1, 502))}),
        ("list_nearby", {"category_ids": None}), ("list_nearby", {"mine": 1}),
        ("list_nearby", {"distance": float("nan")}), ("list_nearby", {"distance": 0}),
        ("list_known_systems", {"limit": 26}), ("list_known_systems", {"query": "a" * 65}),
        ("skip_tutorial", {}), ("list_fleet_join_requests", {}),
    ]:
        try:
            check(rows[name], args)
        except ValueError:
            continue
        raise AssertionError(name)
    print("Guide arguments, type boundaries, list constraints and scope checks passed.")


if __name__ == "__main__":
    main()
