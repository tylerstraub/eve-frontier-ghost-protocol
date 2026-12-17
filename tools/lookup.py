"""Look up Ghost Protocol documentation offline. Prints JSON and never connects to a client."""
import argparse
import hashlib
import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


class Edition:
    def __init__(self, build=None, data=DATA):
        index = json.loads((data / "builds.json").read_bytes())
        self.build = index["current"] if build is None else build
        record = next((r for r in index["builds"] if r["build"] == self.build), None)
        if not record:
            raise ValueError(f"Unknown build {self.build}. See data/builds.json.")
        if "snapshot_sha256" not in record:
            raise ValueError(f"Build {self.build} is comparison only. "
                             f"Request {record['client_api_baseline']} explicitly for comparison.")

        def load(suffix="", evidence="static"):
            raw = (data / f"{self.build}{suffix}.json").read_bytes()
            if not suffix and hashlib.sha256(raw).hexdigest() != record["snapshot_sha256"]:
                raise ValueError("Declaration snapshot hash mismatch")
            doc = json.loads(raw)
            if doc["build"] != self.build or doc["evidence"] != evidence:
                raise ValueError(f"Build or evidence mismatch in {self.build}{suffix}.json")
            return doc

        entries = load()["entries"]
        self.rows = {(r["kind"], r["name"]): r for r in entries}
        if len(self.rows) != len(entries):
            raise ValueError("Duplicate declaration")
        self.notes = load("-notes")
        self.context = load("-conditions")
        self.proposals = load("-reconciliation", "proposed")["events"]

    def listing(self, kind=None, group=None, scope=None, effect=None):
        filters = dict(kind=kind, group=group, scope=scope, effect=effect)
        columns = ("kind", "name", "group", "scope", "effect")
        entries = [{k: row[k] for k in columns} for row in self.rows.values()
                   if all(v is None or row[k] == v for k, v in filters.items())]
        return {"build": self.build, "evidence": "static", "entries": entries}

    def lookup(self, kind, name):
        row = self.rows.get((kind, name))
        if row is None:
            raise ValueError(f"No {kind} named {name} in build {self.build}")
        stem = f"data/{self.build}"
        sources = [stem + ".json", stem + "-notes.json"]
        result = {"build": self.build, "sources": sources,
                  "static": {"declaration": row, "notes": self.notes[kind + "s"][name]}}
        if kind == "command":
            variants = [set(keys) for keys in result["static"]["notes"].get("key_sets", [])]
            if len(variants) > 1:
                common = set.intersection(*variants)
                result["static"]["key_set_summary"] = {
                    "common": sorted(common), "varying": sorted(set.union(*variants) - common)}
            sources.append(stem + "-conditions.json")
            result["static"]["conditions"] = {
                key: self.context["conditions"][key] for key in row.get("requires", [])}
            for key in ("argument_reads", "argument_notes"):
                result["static"][key] = self.context[key].get(name, {})
        else:
            sources.append(stem + "-reconciliation.json")
            if "event_sources" in self.notes:
                result["static"]["producer"] = self.notes["event_sources"][name]
            result["proposed"] = self.proposals[name]
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", type=int, help="default to builds.json current")
    sub = parser.add_subparsers(dest="action", required=True)
    listing = sub.add_parser("list", help="list matching declarations")
    listing.add_argument("--kind", choices=["command", "event"])
    listing.add_argument("--group")
    listing.add_argument("--scope")
    listing.add_argument("--effect", choices=["read", "act", "value"])
    for kind in ("command", "event"):
        sub.add_parser(kind).add_argument("name")
    args = parser.parse_args()
    try:
        edition = Edition(args.build)
        if args.action == "list":
            result = edition.listing(args.kind, args.group, args.scope, args.effect)
        else:
            result = edition.lookup(args.action, args.name)
    except (KeyError, ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
