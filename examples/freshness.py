"""Fictional responses and local cache policy. No game access or transport."""
import re


def exact_id(value):
    """Accept only the canonical decimal subset used by this example."""
    if type(value) is int:
        return str(value)
    if type(value) is str and re.fullmatch(r"0|-?[1-9][0-9]*", value):
        return value
    raise ValueError("Expected an exact identifier")


def complete_contacts(result):
    """Return an ID index for one decoded query, or None for uncertain coverage."""
    if not isinstance(result, dict) or result.get("truncated") is not False:
        return None
    if not isinstance(result.get("objects"), list):
        return None
    contacts = {}
    for row in result["objects"]:
        if not isinstance(row, dict):
            return None
        try:
            key = exact_id(row.get("ball_id"))
        except ValueError:
            return None
        if key in contacts:
            return None
        contacts[key] = row
    return contacts


class Nearby:
    """One fixed query, one serialized event loop. None means unknown."""

    def __init__(self):
        self.invalidate()

    def invalidate(self):
        # Rotate on gaps, session changes and jumps, even on a return to A.
        self.session = object()
        self.pending = self.contacts = None

    def begin(self):
        # A newer request supersedes any older reply for this query.
        self.pending = object()
        self.contacts = None
        return self.pending

    def changed(self, session):
        # A current arrival during a read leaves ordering ambiguous.
        if session is self.session:
            self.pending = self.contacts = None

    def finish(self, request, result):
        if request is None or request is not self.pending:
            return False
        self.pending = None
        contacts = complete_contacts(result)
        self.contacts = None if contacts is None else set(contacts)
        return self.contacts is not None


def main():
    view = Nearby()
    # Minimal excerpts after decoding, with two withheld item IDs.
    full = {"truncated": False, "objects": [
        {"ball_id": "9007199254740993", "item_id": 0},
        {"ball_id": 9007199254740992, "item_id": 0},
    ]}
    empty = {"truncated": False, "objects": []}
    old_stream, old_request = view.session, view.begin()
    view.invalidate()  # A to B
    view.invalidate()  # B to A
    assert view.finish(view.begin(), full)
    view.changed(old_stream)
    assert not view.finish(old_request, empty)
    assert view.contacts == {"9007199254740992", "9007199254740993"}
    first, second = view.begin(), view.begin()
    assert view.finish(second, empty)
    assert not view.finish(first, full) and view.contacts == set()
    pending = view.begin()
    view.changed(view.session)
    assert not view.finish(pending, empty) and view.contacts is None
    for bad in ({"truncated": True, "objects": []}, {}, {"objects": []},
                {"truncated": False, "objects": [{"ball_id": "1"}, {"ball_id": 1}]}):
        assert not view.finish(view.begin(), bad) and view.contacts is None
    assert view.finish(view.begin(), full)
    view.invalidate()
    assert view.contacts is None
    for invalid in (True, 1.0, "01", "1e3", None):
        try:
            exact_id(invalid)
        except ValueError:
            continue
        raise AssertionError("Accepted an ambiguous ID")
    print("Synthetic stale replies, stream changes, partial results and exact IDs passed.")


if __name__ == "__main__":
    main()
