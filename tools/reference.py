"""Build the Markdown reference or check the committed pages. No game access."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import rpc_schema

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/3869583.json"
OUT = ROOT / "reference"


def code(value):
    return "`" + str(value) + "`"


def result_notes(note, groups):
    lines = []
    if note.get("warning"):
        lines.extend(["**Compatibility** " + note["warning"], ""])
    for keys in note.get("key_sets", []):
        lines.extend(["**Return path** " + ", ".join(map(code, keys)), ""])
    if note.get("partial_keys"):
        lines.extend(["**Partial result** " + ", ".join(map(code, note["partial_keys"])), ""])
    if note.get("conditional_keys"):
        lines.extend(["**Conditional fields** " + ", ".join(map(code, note["conditional_keys"])), ""])
    if note.get("result_path"):
        lines.extend([note["result_path"], ""])
    for path, keys in note.get("nested", {}).items():
        lines.extend(["**Inside " + code(path) + "** " + ", ".join(map(code, keys)), ""])
    if note.get("game_errors"):
        lines.extend(["**Possible game errors** " + ", ".join(map(code, note["game_errors"])), ""])
    for reason, mode in note.get("delegated_game_errors", {}).items():
        explanation = {"validation_raises": "raised during validation",
                       "caller_raises": "returned by a helper and raised by its caller"}[mode]
        lines.extend([f"**[Delegated refusal](../docs/results.md#refusal-evidence)** {code(reason)} is {explanation}.", ""])
    if note.get("helper_errors"):
        lines.extend(["**[Shared helper reasons](../docs/results.md#refusal-evidence)** "
                      + ", ".join(map(code, note["helper_errors"])), ""])
    if note.get("error_prefixes"):
        lines.extend(["**Reason prefixes** " + ", ".join(map(code, note["error_prefixes"])), ""])
    if note.get("mentions"):
        refs = [f"[{code(n)}]({groups[n]}.md#command-{n})" for n in note["mentions"]]
        lines.extend(["**Related names** " + " · ".join(refs), ""])
    return lines


def condition_title(key):
    return key.replace("module_command(", "Module ").rstrip(")")


def condition_page(checks, commands):
    lines = ["# Availability conditions", "",
             "[Directory](README.md) · [How availability works](../docs/availability.md)", "",
             "Static evidence for build 3869583. Each heading links back to all commands "
             "declaring the check. The situation key is the spelling expected in "
             "`available_commands`. Reasons are examples, not an exhaustive list.", ""]
    for key, check in checks.items():
        links = [f"[{code(n)}]({r['group']}.md#command-{n})"
                 for n, r in commands.items() if key in r.get("requires", [])]
        lines += ["## " + condition_title(key), "", check["meaning"], "",
                  "**Situation** " + code(check["situation"]) + " · **Possible reasons** "
                  + ", ".join(map(code, check["reasons"])), "",
                  f"**Commands ({len(links)})** " + " · ".join(links), ""]
    return "\n".join(lines)


def detail(row, notes, groups, context):
    title = row["kind"].title() + " " + row["name"]
    lines = ["## " + title, ""]
    info = [code(row["scope"]) + " scope", code(row["effect"]) + " effect"]
    if "max_duration_s" in row:
        info.append(f'{row["max_duration_s"]:g} s budget')
    if row.get("wallet_when"):
        info.append("**Wallet may be required**")
    if row.get("detached"):
        info.append("Detached")
    lines.extend([" · ".join(info), ""])
    if row.get("requires"):
        links = []
        for key in row["requires"]:
            anchor = condition_title(key).lower().replace(" ", "-")
            links.append(f"[{code(key)}](conditions.md#{anchor})")
        lines.extend(["**Declared conditions** " + ", ".join(links), ""])
    if row.get("untrusted"):
        lines.extend(["**Untrusted output paths** " + ", ".join(map(code, row["untrusted"])), ""])
    if row["kind"] == "event":
        lines.extend([notes["events"][row["name"]], ""])
        producer = notes["event_sources"][row["name"]]
        if producer:
            lines.extend(["**Producer** " + producer, ""])
    if not row["fields"]:
        lines.extend(["No arguments." if row["kind"] == "command" else "No payload fields.", ""])
    else:
        name = "Argument" if row["kind"] == "command" else "Payload field"
        lines += [f"| {name} | Type | Required or default | Constraints |", "|---|---|---|---|"]
        for key, field in row["fields"].items():
            default = "Required"
            if "default" in field:
                default = "Omit" if field["default"] is None else code(json.dumps(field["default"]))
            limits = [code(k + "=" + json.dumps(v)) for k, v in field.items()
                      if k not in ("type", "default")]
            lines.append(f'| {code(key)} | {code(field["type"])} | {default} | {", ".join(limits) or "—"} |')
        lines.append("")
    if row["kind"] == "command":
        reads = context["argument_reads"].get(row["name"], {})
        hints = context["argument_notes"].get(row["name"], {})
        for field in row["fields"]:
            if field in hints:
                lines.extend([code(field) + " — " + hints[field], ""])
            if field in reads:
                refs = [f"[{code(n)}]({groups[n]}.md#command-{n})" for n in reads[field]]
                lines.extend([f"**Reads for {code(field)}** " + " · ".join(refs), ""])
        lines.extend(result_notes(notes["commands"][row["name"]], groups))
    return lines


def lookup_pages(commands, links, notes):
    """Index explicit parameter references, never infer links from similar IDs."""
    def link(name):
        return f'[{code(name)}]({commands[name]["group"]}.md#command-{name})'

    def required(name):
        return [f for f, spec in commands[name]["fields"].items() if "default" not in spec]

    reverse = {}
    for name, params in links.items():
        for field, sources in params.items():
            if len(set(sources)) != len(sources):
                raise ValueError(f"Duplicate reference for {name}.{field}")
            for source in sources:
                reverse.setdefault(source, {}).setdefault(name, []).append(field)

    reads = sorted(n for n, row in commands.items() if row["effect"] == "read")
    # A level measures annotation depth. Every required field needs at least
    # one candidate from an earlier level. Cycles without a starting point stop.
    depths = {n: 0 for n in reads if not required(n)}
    level = 1
    while True:
        found = [n for n in reads if n not in depths and all(
            any(s in depths for s in links.get(n, {}).get(f, [])) for f in required(n))]
        if not found:
            break
        depths.update(dict.fromkeys(found, level))
        level += 1

    intro = ["Build 3869583 · Static · [Worked examples and limits](../docs/lookups.md)", ""]
    lines = ["# Read lookup map", ""] + intro + [
        f"{len(reads)} reads. The levels count references in required argument notes. "
        "They do not predict successful calls. A dash means no recorded entry.", "",
        "[Reverse index](consumers.md) · [Condition index](conditions.md)", ""]
    for depth in [*sorted(set(depths.values())), None]:
        names = [n for n in reads if depths.get(n) == depth]
        if not names:
            continue
        label = "No complete lookup path" if depth is None else (
            "No required arguments" if depth == 0 else f"Lookup depth {depth}")
        lines += [f"## {label}", "", f"{len(names)} read" + ("s" if len(names) != 1 else ""), "",
                  "| Read | Scope | Required arguments and related reads | Conditions | Possible errors |",
                  "|---|---|---|---|---|"]
        for n in names:
            row = commands[n]
            fields = []
            for f in required(n):
                sources = links.get(n, {}).get(f, [])
                fields.append(code(f) + " ← " + (" or ".join(map(link, sources)) or "unspecified"))
            conditions = ", ".join(map(code, row.get("requires", [])))
            errors = ", ".join(map(code, notes[n].get("game_errors", [])))
            if notes[n].get("helper_errors"):
                shared = ", ".join(map(code, notes[n]["helper_errors"]))
                errors += ("<br>" if errors else "") + "Shared helper · " + shared
            lines.append(f'| {link(n)} | {row["scope"]} | {"<br>".join(fields) or "—"} | '
                         f'{conditions or "—"} | {errors or "—"} |')
        lines.append("")
    yield "reads.md", "\n".join(lines)

    count = sum(len(fields) for users in reverse.values() for fields in users.values())
    lines = ["# Which arguments mention this read?", ""] + intro + [
        f"{count} mentions across {len(reverse)} reads. These are documentation links. "
        "A mention can explain units or context. Check the result before reusing a value.", "",
        "[Read lookup map](reads.md) · [Permissions](../docs/permissions.md)", "",
        "| Referenced read | Distinct commands | Read | Act | Value |", "|---|---:|---:|---:|---:|"]
    order = sorted(reverse, key=lambda n: (-len(reverse[n]), n))
    for source in order:
        users = reverse[source]
        counts = [sum(commands[n]["effect"] == effect for n in users)
                  for effect in ("read", "act", "value")]
        lines.append(f"| [{code(source)}](#{source}) | {len(users)} | "
                     + " | ".join(map(str, counts)) + " |")
    for source in order:
        lines += ["", "## " + source, "", "See " + link(source) + " for the source read.", "",
                  "| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |",
                  "|---|---|---|---|---|"]
        for n, fields in sorted(reverse[source].items()):
            row = commands[n]
            req = required(n)
            cols = [", ".join(code(f) for f in fields if (f in req) == flag) or "—"
                    for flag in (True, False)]
            lines.append(f'| {link(n)} | {row["effect"]} | {row["scope"]} | {cols[0]} | {cols[1]} |')
    yield "consumers.md", "\n".join(lines) + "\n"


def reconciliation_page(rows, commands, notes):
    plan = json.loads(DATA.with_name("3869583-reconciliation.json").read_text())
    events = {row["name"]: row for row in rows if row["kind"] == "event"}
    if (plan["build"], plan["evidence"]) != (3869583, "proposed") or plan["events"].keys() != events.keys():
        raise ValueError("Mismatched reconciliation plan")
    lines = ["# After an event", "",
             "Build 3869583 · Proposed checks from static declarations · [Handling stale replies](../docs/freshness.md)", "",
             "These are leads for checking current state or recent history. A later read cannot prove "
             "delivery, ordering or the original cause. Fields may be absent. Check availability first.", "",
             "Group related changes into one refresh where possible. Keep separate requests for "
             "different modules. Never fetch every row just to diagnose a quiet stream.", "",
             "| Event | Candidate read and required inputs | Possible result fields | Interpretation |",
             "|---|---|---|---|"]
    for name, event in sorted(events.items()):
        entry = plan["events"][name]
        read, fields = entry["read"], entry["fields"]
        target = "No direct check identified"
        if read is None:
            if fields:
                raise ValueError("Fields without read for " + name)
        else:
            row = commands[read]
            note = notes[read]
            known = set(note.get("partial_keys", []))
            for keys in note.get("key_sets", []):
                known.update(keys)
            if (row["scope"], row["effect"]) != ("observe", "read") or not fields or not set(fields) <= known:
                raise ValueError("Invalid reconciliation read or field for " + name)
            target = f'[{code(read)}]({row["group"]}.md#command-{read})'
            for key, spec in row["fields"].items():
                if "default" not in spec:
                    if key not in event["fields"] or event["fields"][key]["type"] != spec["type"]:
                        raise ValueError("Unmatched input for " + name)
                    target += " with " + code(key)
        source = f'[{code(name)}]({event["group"]}.md#event-{name})'
        lines.append(f'| {source} | {target} | {", ".join(map(code, fields)) or "—"} | {entry["guidance"]} |')
    return "\n".join(lines) + "\n"


def pages():
    data = json.loads(DATA.read_text())
    rows = data["entries"]
    if data["build"] != 3869583 or data["evidence"] != "static":
        raise ValueError("Unexpected snapshot")
    seen = set()
    for row in rows:
        key = row["kind"], row["name"]
        if key in seen or key[0] not in ("command", "event"):
            raise ValueError(key)
        seen.add(key)
        for text in (row["name"], row["group"], row["scope"], *row["fields"]):
            if not re.fullmatch("[a-z][a-z0-9_]*", text):
                raise ValueError(text)
        if row["effect"] not in ("read", "act", "value"):
            raise ValueError(key)
    if [sum(k == kind for k, _ in seen) for kind in ("command", "event")] != [297, 44]:
        raise ValueError("Unexpected entry count")
    notes = json.loads(DATA.with_name("3869583-notes.json").read_text())
    groups = {r["name"]: r["group"] for r in rows if r["kind"] == "command"}
    if notes["build"] != data["build"] or notes["evidence"] != data["evidence"]:
        raise ValueError("Mismatched evidence")
    for kind in ("command", "event"):
        if set(notes[kind + "s"]) != {n for k, n in seen if k == kind}:
            raise ValueError("Missing or stale notes for " + kind)
    if notes["event_sources"].keys() != notes["events"].keys():
        raise ValueError("Event producer coverage changed")
    if {name for name, text in notes["event_sources"].items() if not text} != {"chat_message"}:
        raise ValueError("Review unresolved event producers")
    for name, entry in notes["commands"].items():
        if not any(entry.get(k) for k in ("key_sets", "partial_keys", "warning")):
            raise ValueError("No result evidence for " + name)
        if bool(entry.get("partial_keys")) != bool(entry.get("result_path")):
            raise ValueError("Missing or misplaced result explanation for " + name)
        nested = entry.get("nested", {})
        roots = set(entry.get("partial_keys", []) + entry.get("conditional_keys", []))
        for variant in entry.get("key_sets", []):
            roots.update(variant)
        for path in nested:
            parent, _, key = path.rpartition(".")
            if key == "*" and parent in roots:
                continue
            if key.removesuffix("[]") not in (nested.get(parent, []) if parent else roots):
                raise ValueError(f"Unknown result path {name}.{path}")
        fields = entry.get("key_sets", []) + list(nested.values())
        fields += [entry[k] for k in ("partial_keys", "conditional_keys", "game_errors",
                                      "helper_errors", "error_prefixes") if k in entry]
        delegated = entry.get("delegated_game_errors", {})
        if not delegated.keys() <= set(entry.get("game_errors", [])) or any(
                mode not in {"validation_raises", "caller_raises"} for mode in delegated.values()):
            raise ValueError("Invalid delegated refusal for " + name)
        if set(entry.get("game_errors", [])) & set(entry.get("helper_errors", [])):
            raise ValueError("Duplicate refusal evidence for " + name)
        if any(not prefix.endswith("_") for prefix in entry.get("error_prefixes", [])):
            raise ValueError("Invalid reason prefix for " + name)
        for keys in fields:
            if not keys or len(keys) != len(set(keys)) or any(
                    not re.fullmatch("[A-Za-z_][A-Za-z_0-9]*", v) for v in keys):
                raise ValueError("Invalid key list for " + name)
    context = json.loads(DATA.with_name("3869583-conditions.json").read_text())
    commands = {r["name"]: r for r in rows if r["kind"] == "command"}
    checks = context["conditions"]
    if context["build"] != data["build"] or context["evidence"] != data["evidence"]:
        raise ValueError("Mismatched condition snapshot")
    if set(checks) != {k for row in rows for k in row.get("requires", [])}:
        raise ValueError("Condition coverage changed")
    if len({c["situation"] for c in checks.values()}) != len(checks):
        raise ValueError("Duplicate situation key")
    for section in ("argument_reads", "argument_notes"):
        for name, fields in context[section].items():
            if not fields.keys() <= commands[name]["fields"].keys():
                raise ValueError("Unknown argument for " + name)
            if section == "argument_reads":
                for names in fields.values():
                    if not names or any(commands[n]["effect"] != "read" for n in names):
                        raise ValueError("Expected a read for " + name)
    yield "reconciliation.md", reconciliation_page(rows, commands, notes["commands"])
    yield from lookup_pages(commands, context["argument_reads"], notes["commands"])
    yield "conditions.md", condition_page(checks, commands)
    note = "Build 3869583 · Static declarations · [How to read the tables](../docs/catalog.md)"
    index = ["# Command and event directory", "", note, "",
             "[Event checks](reconciliation.md) · [Read lookup map](reads.md) · [Reverse index](consumers.md) · "
             "[Condition index](conditions.md) · [Argument notes](../docs/availability.md)", "",
             "Find a name on this page, then follow its link for fields and limits. "
             "The same name can be both a command and an event.", "",
             "| Group | Commands | Events |", "|---|---:|---:|"]
    links = []
    for group in sorted({r["group"] for r in rows}):
        entries = [r for r in rows if r["group"] == group]
        n = sum(r["kind"] == "command" for r in entries)
        index.append(f"| [{group}]({group}.md) | {n} | {len(entries)-n} |")
        lines = [f"# {group}", "", "[Directory](README.md) · " + note, ""]
        links += ["", "## " + group, ""]
        for kind in ("command", "event"):
            refs = [f'[{code(r["name"])}]({group}.md#{kind}-{r["name"]})'
                    for r in entries if r["kind"] == kind]
            if refs:
                links += [f"**{kind.title()}s** " + " · ".join(refs), ""]
        for row in entries:
            lines.extend(detail(row, notes, groups, context))
        yield group + ".md", "\n".join(lines).rstrip() + "\n"
    yield "README.md", "\n".join(index + links).rstrip() + "\n"


def check_coverage():
    """Keep the published coverage table consistent with the reviewed notes."""
    notes = json.loads(DATA.with_name(f"{DATA.stem}-notes.json").read_text())["commands"]
    guide = (ROOT / "docs/results.md").read_text()
    for field, label in (("key_sets", "Return path"), ("partial_keys", "Partial result"),
                         ("nested", "Inside"), ("game_errors", "Possible game errors"),
                         ("helper_errors", "Shared helper reasons"), ("mentions", "Related names")):
        count = sum(bool(note.get(field)) for note in notes.values())
        if f"| {label} | {count} commands |" not in guide:
            raise ValueError("Stale result coverage for " + label)
    paths = sum(len(note.get("nested", {})) for note in notes.values())
    keys = 0
    for note in notes.values():
        fields = set(note.get("partial_keys", [])) | set(note.get("conditional_keys", []))
        fields.update(key for variant in note.get("key_sets", []) for key in variant)
        keys += len(fields)
    children = sum(len(fields) for note in notes.values() for fields in note.get("nested", {}).values())
    if f"**{keys:,} top-level keys**" not in guide or f"**{children:,} nested fields**" not in guide:
        raise ValueError("Stale result field totals")
    reasons = sum(bool(note.get("game_errors") or note.get("helper_errors")) for note in notes.values())
    if f"{paths} selected nested paths" not in guide or f"total of {reasons} commands" not in guide:
        raise ValueError("Stale nested field or refusal counts")


def check_builds():
    registry = json.loads(DATA.with_name("builds.json").read_text())
    current = registry["current"]
    records = {r["build"]: r for r in registry["builds"]}
    if len(records) != len(registry["builds"]) or DATA.stem != str(current):
        raise ValueError("Duplicate or stale client build")
    editions = {b for b, r in records.items() if "snapshot_sha256" in r}
    snapshots = {int(p.stem) for p in DATA.parent.glob("*.json") if p.stem.isdecimal()}
    if editions != snapshots or current not in editions:
        raise ValueError("Build index and snapshots differ")
    guide = (ROOT / "docs/builds.md").read_text()
    for build, record in records.items():
        hashes = record["sha256"]
        if (record["client_api_baseline"] not in editions
                or set(hashes) != {"code.ccp", "bin64/ghostprotocol.exe"}
                or not all(re.fullmatch("[0-9a-f]{64}", h) for h in hashes.values())):
            raise ValueError(f"Invalid baseline or fingerprints for {build}")
        if "tag" in record and (build not in editions or record["tag"] != f"client-{build}"
                                or f'/tree/{record["tag"]})' not in guide):
            raise ValueError(f"Review tag for {build}")
        if build not in editions:
            continue
        raw = DATA.with_name(f"{build}.json").read_bytes()
        snapshot = json.loads(raw)
        counts = Counter(row["kind"] for row in snapshot["entries"])
        if (snapshot["build"] != build or snapshot["evidence"] != "static"
                or hashlib.sha256(raw).hexdigest() != record["snapshot_sha256"]
                or counts != {"command": record["commands"], "event": record["events"]}
                or f"../data/{build}.json" not in guide):
            raise ValueError(f"Review edition {build}")
    readme = (ROOT / "README.md").read_text()
    for text in (f"Stillness {current}", f"(data/{current}.json)",
                 f'{records[current]["commands"]} commands and {records[current]["events"]} events'):
        if text not in readme:
            raise ValueError("Stale README build or counts")
    for path in DATA.parent.glob("*-mcp.json"):
        mcp = json.loads(path.read_text())
        if (path.stem != f'{mcp["build"]}-mcp' or mcp["build"] not in records
                or mcp["evidence"] != "observed" or mcp["paired"] is not False):
            raise ValueError(f"Review companion evidence for {path.name}")
    schema = re.search(r"data/(\d+)-mcp.json", readme)
    inputs = (ROOT / "docs/mcp-inputs.md").read_text()
    if not schema or f"../{schema[0]}" not in inputs or f"Stillness {schema[1]}" not in inputs:
        raise ValueError("MCP guide and README cite different builds")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    check = parser.parse_args().check
    expected = dict(pages())
    wire_path = DATA.with_name(DATA.stem + "-rpc.schema.json")
    wire = rpc_schema.render(int(DATA.stem))
    if check and wire_path.read_text() != wire:
        raise SystemExit("Stale RPC schema")
    if not check:
        wire_path.write_text(wire)
    if check:
        check_builds()
        check_coverage()
        if set(expected) != {p.name for p in OUT.glob("*.md")}:
            raise SystemExit("Missing or extra reference page")
        for name, text in expected.items():
            if (OUT / name).read_text() != text:
                raise SystemExit("Stale page " + name)
        for path in ROOT.rglob("*.md"):
            for link in re.findall(r'\]\(([^)]+)\)', path.read_text()):
                if link.startswith("https://"):
                    continue
                target, _, anchor = link.partition("#")
                file = path.parent / target if target else path
                if not file.is_file() or not file.resolve().is_relative_to(ROOT):
                    raise SystemExit(f"Broken link in {path.name} to {link}")
                if anchor:
                    headings = {h.lower().replace(" ", "-") for h in
                                re.findall(r"^#+ (.+)$", file.read_text(), re.M)}
                    if anchor not in headings:
                        raise SystemExit("Broken heading " + link)
        print("Verified snapshot, generated pages and Markdown links")
    else:
        OUT.mkdir(exist_ok=True)
        for name, text in expected.items():
            (OUT / name).write_text(text)


if __name__ == "__main__":
    main()
