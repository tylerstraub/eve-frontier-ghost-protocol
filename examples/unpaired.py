"""Compare synthetic test inputs with recorded outcomes. No client or network."""
import json
import math
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


def accepts(schema, value):
    """Only the schema keywords used by these five input objects."""
    kind = schema["type"]
    if kind == "object":
        props = schema.get("properties", {})
        if not isinstance(value, dict) or not set(schema.get("required", [])) <= value.keys():
            return False
        if schema.get("additionalProperties") is False and value.keys() - props.keys():
            return False
        return all(accepts(props[k], v) for k, v in value.items() if k in props)
    if kind == "array":
        return (isinstance(value, list) and len(value) >= schema.get("minItems", 0)
                and all(accepts(schema["items"], item) for item in value))
    if kind == "number":
        return (type(value) in (int, float) and value > schema["exclusiveMinimum"]
                and value <= schema["maximum"])
    if kind == "string":
        return isinstance(value, str)
    raise ValueError("Unreviewed type " + kind)


def main():
    schemas = json.loads((DATA / "3856649-mcp.json").read_text())
    report = json.loads((DATA / "3856649-unpaired.json").read_text())
    assert report["build"] == schemas["build"] == 3856649
    assert report["paired"] is schemas["paired"] is False
    assert report["modes"] == ["ordinary", "--meta"]
    tools = schemas["tools"]
    seen = set()
    counts = Counter()
    for case in report["cases"]:
        name, args, outcome = case["tool"], case["arguments"], case["outcome"]
        key = name, json.dumps(args, sort_keys=True)
        assert key not in seen
        seen.add(key)
        valid = accepts(tools[name]["inputSchema"], args)
        expected = "invalid_params"
        if valid:
            expected = "empty_selection" if name == "use_character" and not args else "no_client"
        assert outcome == expected, key
        counts[outcome] += 1
    assert {name for name, _ in seen} == tools.keys()
    assert counts == {"invalid_params": 10, "no_client": 8, "empty_selection": 1}
    timeout = tools["wait_for_event"]["inputSchema"]["properties"]["timeout_s"]
    for invalid in (True, False, math.nan, math.inf, -math.inf, "1"):
        assert not accepts(timeout, invalid)
    print("19 recorded cases across five unpaired tools agree with the input schemas.")


if __name__ == "__main__":
    main()
