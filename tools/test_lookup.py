"""Offline regression tests for command and event retrieval."""
import json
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
