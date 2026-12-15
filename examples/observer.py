"""Synthetic example only. Does not access a game, network or account."""
import json
from pathlib import Path

if __package__:
    from .arguments import check
    from .freshness import Nearby, complete_contacts, exact_id
else:
    from arguments import check
    from freshness import Nearby, complete_contacts, exact_id

HERE = Path(__file__).resolve().parent


class Observer:
    def __init__(self, fixture):
        if fixture.get("synthetic") is not True:
            raise ValueError("Expected a synthetic fixture")
        rows = json.loads((HERE.parent / "data/3847335.json").read_text())["entries"]
        self.index = {(r["kind"], r["name"]): r for r in rows}
        self.calls = fixture["calls"]
        for sample in self.calls:
            check(self.index["command", sample["command"]], sample["arguments"])
        self.objects = None

    def read(self, command, **arguments):
        # Python dictionary equality alone accepts 42.0 for 42.
        check(self.index["command", command], arguments)
        for sample in self.calls:
            if sample["command"] == command and sample["arguments"] == arguments:
                return sample["result"]
        raise LookupError("No matching example")

    def apply(self, record):
        if record.get("gap"):
            self.objects = None
        elif "snapshot" in record:
            self.objects = complete_contacts(record["snapshot"])
        elif self.objects is not None:
            row = record["payload"]
            try:
                key = exact_id(row["ball_id"])
            except (KeyError, TypeError, ValueError):
                self.objects = None
                return None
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
    index = observer.index
    for sample in fixture["calls"]:
        name = sample["command"]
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
    try:
        observer.read("get_direction", ball_id=42.0)
    except ValueError:
        pass
    else:
        raise AssertionError("Float matched integer ID")
    assert observer.read("get_direction", ball_id=42)["ball_id"] == 42
    view = Nearby()
    empty = {"truncated": False, "objects": []}
    for bad in ({"objects": []}, {"truncated": True}, dict(empty, truncated=None),
                dict(empty, truncated=0), dict(empty, objects=[{}]),
                dict(empty, objects=[{"ball_id": True}]),
                dict(empty, objects=[{"ball_id": "42"}, {"ball_id": 42}])):
        assert observer.apply({"snapshot": empty}) == 0
        assert view.finish(view.begin(), empty)
        assert observer.apply({"snapshot": bad}) is None
        assert not view.finish(view.begin(), bad) and view.contacts is None
    assert observer.apply({"snapshot": empty}) == 0
    assert observer.apply({"event": "object_added", "payload": {"ball_id": 42.0}}) is None
    print("Synthetic contact counts:", counts)
    print("Missing range field, explicit false, exact IDs and gap recovery passed.")


if __name__ == "__main__":
    main()
