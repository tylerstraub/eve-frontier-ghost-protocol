"""Synthetic example only. Does not access a game, network or account."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


class Observer:
    def __init__(self, fixture):
        if fixture.get("synthetic") is not True:
            raise ValueError("Expected a synthetic fixture")
        self.calls = fixture["calls"]
        self.objects = None

    def read(self, command, **arguments):
        for sample in self.calls:
            if sample["command"] == command and sample["arguments"] == arguments:
                return sample["result"]
        raise LookupError("No matching example")

    def apply(self, record):
        if record.get("gap"):
            self.objects = None
        elif "snapshot" in record:
            snapshot = record["snapshot"]
            # This tiny example only counts contacts in its fictional scene.
            # A capped snapshot would not establish a complete set.
            self.objects = None if snapshot["truncated"] else {
                str(row["ball_id"]): row for row in snapshot["objects"]
            }
        elif self.objects is not None:
            row = record["payload"]
            key = str(row["ball_id"])
            if record["event"] == "object_added":
                self.objects[key] = row
            elif record["event"] == "object_removed":
                self.objects.pop(key, None)
            else:
                raise ValueError("Unexpected event")
        return None if self.objects is None else len(self.objects)


def main():
    fixture = json.loads((HERE / "observer.json").read_text())
    observer = Observer(fixture)
    root = HERE.parent / "data"
    notes = json.loads((root / "3847335-notes.json").read_text())["commands"]
    rows = json.loads((root / "3847335.json").read_text())["entries"]
    index = {(r["kind"], r["name"]): r for r in rows}
    for sample in fixture["calls"]:
        name = sample["command"]
        command = index["command", name]
        assert (command["scope"], command["effect"]) == ("observe", "read")
        assert sample["arguments"].keys() <= command["fields"].keys()
        assert any(set(keys) == sample["result"].keys() for keys in notes[name]["key_sets"])
    for record in fixture["stream"]:
        if "event" in record:
            assert record["payload"].keys() == index["event", record["event"]]["fields"].keys()
        if "snapshot" in record:
            assert record["snapshot"].keys() == set(notes["list_nearby"]["key_sets"][0])
    assert "in_range" not in observer.read("get_jump_drive_range")
    assert observer.read("get_jump_drive_range", solar_system_id=101)["in_range"] is False
    counts = [observer.apply(record) for record in fixture["stream"]]
    assert counts == [0, 1, 2, 1, None, None, 0]
    assert observer.apply({"snapshot": {"truncated": True}}) is None
    print("Synthetic contact counts:", counts)
    print("Missing range field, explicit false, exact IDs and gap recovery passed.")


if __name__ == "__main__":
    main()
