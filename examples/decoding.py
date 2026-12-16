"""Offline examples for a few 3856649 response shapes. No client connection."""
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def correlate(expected, replies):
    """This example uses nonempty string IDs and leaves missing replies unknown."""
    ids = set(expected)
    if not 1 <= len(expected) <= 16 or len(ids) != len(expected):
        raise ValueError("Expected 1 to 16 distinct IDs")
    if not all(isinstance(x, str) and x for x in ids):
        raise ValueError("Use nonempty string IDs")
    if not isinstance(replies, list):
        raise ValueError("Check for a batch-level error")
    found = {}
    for row in replies:
        key = row.get("id")
        if key not in ids or key in found:
            raise ValueError("Unexpected or duplicate reply")
        if row.get("jsonrpc") != "2.0" or ("result" in row) == ("error" in row):
            raise ValueError("Expected exactly one result or error")
        found[key] = row
    return {key: found.get(key) for key in expected}


def error_codes(reply):
    error = reply["error"]
    data = error.get("data", {})
    return error["code"], data.get("code"), data.get("detail", {}).get("reason")


def expand(value, parts, path=""):
    """Resolve the simple field and array templates in this build."""
    if not parts:
        yield path
        return
    head, *rest = parts
    if head == "*" and isinstance(value, list):
        for index, child in enumerate(value):
            yield from expand(child, rest, f"{path}/{index}")
    elif isinstance(value, dict) and head in value:
        escaped = head.replace("~", "~0").replace("/", "~1")
        yield from expand(value[head], rest, f"{path}/{escaped}")


def expected_paths(entry, value):
    return {path for template in entry.get("untrusted", [])
            for path in expand(value, template[1:].split("/"))}


def event_parts(entry, payload):
    """Separate annotations without losing them. Flag shape drift for review."""
    fields = dict(payload)
    paths = fields.pop("untrusted", None)
    if fields.keys() != entry["fields"].keys():
        raise ValueError("Changed event fields")
    if entry.get("untrusted"):
        if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
            raise ValueError("Missing or malformed metadata")
        if set(paths) != expected_paths(entry, fields):
            raise ValueError("Review unexpected paths")
    elif "untrusted" in payload:
        raise ValueError("New metadata")
    return fields, paths


def must_reject(function, *args):
    try:
        function(*args)
    except ValueError:
        return
    raise AssertionError("Expected a rejection")


def check_template_coverage(rows, guide):
    notes = json.loads((ROOT / "data/3856649-notes.json").read_text())["commands"]
    counts = {"partial": 0, "refusal": 0}
    missing = {}
    total = 0
    for row in rows:
        if row["kind"] != "command":
            continue
        name = row["name"]
        note = notes[name]
        recorded = set(note.get("partial_keys", []))
        recorded.update(note.get("conditional_keys", []))
        for keys in note.get("key_sets", []):
            recorded.update(keys)
        for template in row.get("untrusted", []):
            total += 1
            parts = template[1:].replace("/*", "[]").split("/")
            if parts[0].removesuffix("[]") in recorded:
                for i, part in enumerate(parts[1:], 1):
                    parent = ".".join(parts[:i])
                    assert part.removesuffix("[]") in note["nested"][parent], (name, template)
                continue
            if "partial_keys" in note:
                counts["partial"] += 1
                missing.setdefault(name, []).append(template)
            else:
                assert "warning" in note and "key_sets" not in note
                counts["refusal"] += 1
    assert total == 190 and counts == {"partial": 10, "refusal": 16}
    table = guide.split("## Check paths before selecting fields")[1]
    documented = {}
    for line in table.splitlines():
        if line.startswith("| ["):
            name = line.split("[", 1)[1].split("]", 1)[0]
            documented[name] = re.findall(r"`(/[^`]+)`", line)
    assert missing == documented and len(missing) == 5


def main():
    rows = json.loads((ROOT / "data/3856649.json").read_text())["entries"]
    index = {(r["kind"], r["name"]): r for r in rows}
    # Exercise the actual fictional examples printed in the guide.
    guide = (ROOT / "docs/decoding.md").read_text()
    check_template_coverage(rows, guide)
    error, event = [json.loads(block) for block in re.findall(r"```json\n(.*?)\n```", guide, re.S)]
    ok = {"jsonrpc": "2.0", "id": "range-1", "result": {"range_ly": 0}}
    ids = ["range-1", "bearing-7", "missing"]
    answers = correlate(ids, [error, ok])
    assert answers["missing"] is None and answers["range-1"]["result"]["range_ly"] == 0
    assert error_codes(answers["bearing-7"]) == (-32000, "game_error", "unknown_object")
    must_reject(correlate, ids, error)
    must_reject(correlate, ids, [ok, ok])
    must_reject(correlate, ids, [dict(ok, error={})])
    must_reject(correlate, [str(i) for i in range(17)], [])
    params = event["params"]
    entry = index["event", params["event"]]
    payload = params["payload"]
    fields, markers = event_parts(entry, payload)
    assert fields.keys() == {"subject", "body"} and markers == ["/subject", "/body"]
    assert "untrusted" in payload
    must_reject(event_parts, entry, fields)
    must_reject(event_parts, entry, dict(payload, extra=1))
    must_reject(event_parts, entry, dict(payload, untrusted=[]))
    migration = (ROOT / "docs/changes-3856649.md").read_text()
    arrival = json.loads(migration.split("```json\n")[1].split("```")[0])
    cast = index["event", "cast_arrived"]
    fields, markers = event_parts(cast, dict(arrival, untrusted=["/text"]))
    assert markers == ["/text"] and fields["where"] == "deep_space"
    assert fields["outcome"] == "broke" and fields["short"] == 0.25
    must_reject(event_parts, cast, arrival)
    near = index["command", "list_nearby"]
    scene = {"objects": [{"name": "A"}, {"name": "B", "owner_name": None}]}
    assert expected_paths(near, scene) == {"/objects/0/name", "/objects/1/name",
                                          "/objects/1/owner_name"}
    assert expected_paths(near, {"objects": []}) == set()
    nest = {"shells": [{"name": "Example"}], "active_shell": {"name": "Example"}}
    flat = {"/shells/0/name", "/active_shell/name"}
    assert expected_paths(index["command", "list_nest"], nest) == flat
    assert expected_paths(index["command", "activate_shell"], {"nest": nest}) == {
        "/nest" + path for path in flat
    }
    fleet = index["command", "get_fleet_structure"]
    wings = [{"squads": []}, {"squads": [{"name": "Example"}]}]
    assert expected_paths(fleet, {"wings": wings}) == {"/wings/1/squads/0/name"}
    assert expected_paths(fleet, {"wings": wings[1:]}) == {"/wings/0/squads/0/name"}
    print("Synthetic batch, error, event metadata and wildcard checks passed.")


if __name__ == "__main__":
    main()
