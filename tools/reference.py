"""Build the Markdown reference or check the committed pages. No game access."""
import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/3847335.json"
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
    for path, keys in note.get("nested", {}).items():
        lines.extend(["**Inside " + code(path) + "** " + ", ".join(map(code, keys)), ""])
    if note.get("game_errors"):
        lines.extend(["**Possible game errors** " + ", ".join(map(code, note["game_errors"])), ""])
    if note.get("mentions"):
        refs = [f"[{code(n)}]({groups[n]}.md#command-{n})" for n in note["mentions"]]
        lines.extend(["**Related names** " + " · ".join(refs), ""])
    return lines


def condition_title(key):
    return key.replace("module_command(", "Module ").rstrip(")")


def condition_page(checks, commands):
    lines = ["# Availability conditions", "",
             "[Directory](README.md) · [How availability works](../docs/availability.md)", "",
             "Static evidence for build 3847335. Each heading links back to all commands "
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


def pages():
    data = json.loads(DATA.read_text())
    rows = data["entries"]
    if data["build"] != 3847335 or data["evidence"] != "static":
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
    if [sum(k == kind for k, _ in seen) for kind in ("command", "event")] != [297, 43]:
        raise ValueError("Unexpected entry count")
    notes = json.loads(DATA.with_name("3847335-notes.json").read_text())
    groups = {r["name"]: r["group"] for r in rows if r["kind"] == "command"}
    if notes["build"] != data["build"] or notes["evidence"] != data["evidence"]:
        raise ValueError("Mismatched evidence")
    for kind in ("command", "event"):
        if set(notes[kind + "s"]) != {n for k, n in seen if k == kind}:
            raise ValueError("Missing or stale notes for " + kind)
    for name, entry in notes["commands"].items():
        if not any(entry.get(k) for k in ("key_sets", "partial_keys", "warning")):
            raise ValueError("No result evidence for " + name)
        fields = entry.get("key_sets", []) + list(entry.get("nested", {}).values())
        fields += [entry[k] for k in ("partial_keys", "game_errors") if k in entry]
        for keys in fields:
            if not keys or len(keys) != len(set(keys)) or any(
                    not re.fullmatch("[A-Za-z_][A-Za-z_0-9]*", v) for v in keys):
                raise ValueError("Invalid key list for " + name)
    context = json.loads(DATA.with_name("3847335-conditions.json").read_text())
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
    yield "conditions.md", condition_page(checks, commands)
    note = "Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)"
    index = ["# Command and event directory", "", note, "",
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    check = parser.parse_args().check
    expected = dict(pages())
    if check:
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
