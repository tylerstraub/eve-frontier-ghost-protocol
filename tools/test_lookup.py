"""Offline regression tests for command and event retrieval."""
import json
import re
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from lookup import DATA, Edition


class LookupTests(unittest.TestCase):
    def test_all_editions(self):
        index = json.loads((DATA / "builds.json").read_bytes())
        self.assertEqual(Edition().build, index["current"])
        for record in index["builds"]:
            if "snapshot_sha256" not in record:
                with self.assertRaisesRegex(ValueError, "comparison only"):
                    Edition(record["build"])
                continue
            edition = Edition(record["build"])
            for kind in ("command", "event"):
                entries = edition.listing(kind)["entries"]
                self.assertEqual(len(entries), record[kind + "s"])
                for entry in entries:
                    result = edition.lookup(kind, entry["name"])
                    self.assertEqual(result["build"], record["build"])
                    declaration = result["static"]["declaration"]
                    self.assertEqual(entry, {key: declaration[key] for key in entry})
                    self.assertEqual("proposed" in result, kind == "event")
                    if kind == "command":
                        self.assertEqual(list(result["static"]["conditions"]),
                                         declaration.get("requires", []))
                    elif result["proposed"]["read"]:
                        follow = edition.lookup("command", result["proposed"]["read"])
                        declaration = follow["static"]["declaration"]
                        self.assertEqual((declaration["scope"], declaration["effect"]), ("observe", "read"))

    def test_delegated_refusals(self):
        current = Edition(3862672)
        found = {name: note["delegated_game_errors"]
                 for name, note in current.notes["commands"].items() if "delegated_game_errors" in note}
        self.assertEqual(found, {
            "get_cast_quote": {"no_deploy_kit": "validation_raises", "not_the_kit": "validation_raises"},
            "preview_recipe": {"no_run": "caller_raises"},
            "start_job": {"no_run": "caller_raises"}})
        for name, reasons in found.items():
            note = current.lookup("command", name)["static"]["notes"]
            self.assertLessEqual(reasons.keys(), set(note["game_errors"]))
            self.assertNotIn("delegated_game_errors", Edition(3856649).notes["commands"][name])

    def test_return_variants(self):
        current = Edition(3862672)
        summaries = {}
        for name in current.notes["commands"]:
            item = current.lookup("command", name)["static"]
            if "key_set_summary" in item:
                summaries[name] = item["key_set_summary"]
        self.assertEqual(len(summaries), 12)
        self.assertEqual(summaries["cast_commit"], {
            "common": ["charge_s", "committed"], "varying": ["off_deg", "pending", "static_id"]})
        self.assertEqual(summaries["activate_module"]["varying"], ["active", "pending"])

    def test_scopes_and_names(self):
        edition = Edition(3856649)
        reads = edition.listing(kind="command", scope="observe", effect="read")["entries"]
        self.assertEqual(len(reads), 103)
        self.assertNotIn("answer_prompt", {r["name"] for r in reads})
        self.assertEqual(edition.lookup("command", "answer_prompt")["static"]["declaration"]["effect"], "act")
        self.assertIn("proposed", edition.lookup("event", "fleet_broadcast"))
        self.assertNotIn("proposed", edition.lookup("command", "fleet_broadcast"))
        self.assertIsNone(edition.lookup("event", "chat_message")["static"]["producer"])
        self.assertNotIn("producer", Edition(3847335).lookup("event", "chat_message")["static"])

    def test_3869583_handoff(self):
        previous, current = Edition(3862672), Edition(3869583)
        self.assertEqual(previous.rows, current.rows)
        self.assertEqual(previous.notes["commands"], current.notes["commands"])
        self.assertEqual(previous.notes["events"], current.notes["events"])

    def test_sigils_handoff(self):
        previous, current = Edition(3856649), Edition(3862672)
        self.assertEqual(previous.rows, current.rows)
        self.assertNotIn("warning", previous.notes["commands"]["set_flight_input"])
        self.assertIn("brake", current.lookup("command", "set_flight_input")["static"]["notes"]["warning"])
        self.assertEqual(current.rows["command", "list_objectives"]["effect"], "read")
        for kind in ("command", "event"):
            self.assertEqual(current.lookup(kind, "fleet_broadcast")["static"]["declaration"]["kind"], kind)

    def test_chista_table(self):
        guide = (DATA.parent / "docs/companion.md").read_text()
        table = guide.split("### Chista command access", 1)[1].split("###", 1)[0]
        names = re.findall(r"`(\w+)`", "\n".join(row for row in table.splitlines() if row.startswith("|")))
        self.assertEqual(len(names), 11)
        self.assertEqual(len(set(names)), 11)
        self.assertNotIn("list_objectives", names)
        edition = Edition(3862672)
        for name in names:
            row = edition.rows["command", name]
            expected = ("ship", "act") if name in {"directional_scan", "set_module_online"} else ("observe", "read")
            self.assertEqual((row["scope"], row["effect"]), expected)

    def test_wrong_build_or_name(self):
        for args in (["--build", "0", "command", "get_direction"],
                     ["--build", "3849587", "command", "get_direction"],
                     ["--build", "3847335", "event", "cast_arrived"],
                     ["command", "cast_arrived"]):
            run = subprocess.run([sys.executable, str(DATA.parent / "tools/lookup.py"), *args],
                                 cwd=DATA, capture_output=True)
            self.assertEqual(run.returncode, 2)
            self.assertFalse(run.stdout)

    def test_inconsistent_files(self):
        with tempfile.TemporaryDirectory() as directory:
            data = Path(directory)
            for source in [DATA / "builds.json", *DATA.glob("3856649*.json")]:
                shutil.copyfile(source, data / source.name)
            notes = data / "3856649-notes.json"
            notes.write_text('{"build": 3847335, "evidence": "static"}')
            with self.assertRaisesRegex(ValueError, "mismatch"):
                Edition(3856649, data)
            (data / "3856649.json").write_text("{}")
            with self.assertRaisesRegex(ValueError, "hash mismatch"):
                Edition(3856649, data)


if __name__ == "__main__":
    unittest.main()
