"""Offline wire checks with fictional data. No connection, grant, lease or command execution."""
import json
from pathlib import Path
import re
import struct
import unittest

ROOT = Path(__file__).resolve().parents[1]
RPC = json.loads((ROOT / "data/3862672-rpc.json").read_text())
LIMIT = RPC["limits"]
COMMANDS = {row["name"]: row for row in json.loads(
    (ROOT / "data/3862672.json").read_text())["entries"] if row["kind"] == "command"}
NUMBER = r"(?:0|[1-9][0-9]{0,8})"
VERSION = re.compile(rf"{NUMBER}\.{NUMBER}\.{NUMBER}(?:\+[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*)?")


def decode_unix(data):
    """Consume one complete request from a synthetic stream, preserving any following bytes."""
    if len(data) < 4:
        raise EOFError
    size, = struct.unpack_from(">I", data)
    if not 0 < size <= LIMIT["unix_request_bytes"]:
        raise ValueError("frame length")
    if len(data) < size + 4:
        raise EOFError
    return json.loads(data[4:size + 4].decode("utf-8")), data[size + 4:]


def request(method, **params):
    return {"jsonrpc": "2.0", "id": "test", "method": method, "params": params}


class Model:
    """Success transitions and selected refusals. Assumes fictional auth and all event scopes."""

    def __init__(self):
        self.state = "new"

    def accept(self, message):
        method = message.get("method")
        params = message.get("params", {})
        if (message.get("jsonrpc") != RPC["jsonrpc"] or type(method) is not str
                or type(params) is not dict or "id" not in message
                or type(message["id"]) not in (int, str, type(None))):
            raise ValueError("example requires valid envelope and id")
        next_state = RPC["states"].get(self.state, {}).get(method)
        if not next_state:
            if self.state == "new":
                self.state = "closed"
            raise ValueError("transition")
        row = RPC["methods"][method]
        if set(row["required"]) - params.keys() or params.keys() - set(row["required"] + row["optional"]):
            if self.state == "new":
                self.state = "closed"
            raise ValueError("params")
        if method == "handshake":
            v = params["ctl_version"]
            if (type(v) is not str or len(v) > LIMIT["version_characters"]
                    or not VERSION.fullmatch(v) or int(v.split(".")[0]) != RPC["protocol"]):
                self.state = "closed"
                raise ValueError("version")
        if method == "subscribe":
            for key in ("events", "groups"):
                if key in params and (type(params[key]) is not list or not params[key]
                                      or any(type(v) is not str for v in params[key])):
                    raise ValueError("selection")
        if "ttl_seconds" in params:
            ttl = params["ttl_seconds"]
            if type(ttl) is not int or not LIMIT["ttl_min_s"] <= ttl <= LIMIT["ttl_max_s"]:
                raise ValueError("ttl")
        self.state = next_state

    def batch_eligibility(self, names):
        """Effect preflight on known names only. Individual outcomes can still differ."""
        if self.state not in {"ready", "subscribed"} or not 1 <= len(names) <= LIMIT["batch"]:
            raise ValueError("batch")
        return [COMMANDS[name]["effect"] == "read" and not COMMANDS[name].get("detached")
                for name in names]


class WireTests(unittest.TestCase):
    def setUp(self):
        self.model = Model()
        self.model.accept(request("handshake", ctl_version="1.0.0+sample.1"))

    def test_guide(self):
        text = (ROOT / "docs/rpc.md").read_text()
        first, reply = map(json.loads, re.findall(r"```json\n(.*?)\n```", text, re.S))
        model = Model()
        model.accept(first)
        self.assertEqual(model.state, "ready")
        self.assertEqual(reply, {"jsonrpc": "2.0", "id": first["id"], "result": {"protocol": 1}})

    def test_frames(self):
        body = '{"label":"☀"}'.encode()
        frame = struct.pack(">I", len(body)) + body
        self.assertEqual(decode_unix(frame * 2), ({"label": "☀"}, frame))
        for part in (frame[:3], frame[:-1]):
            self.assertRaises(EOFError, decode_unix, part)
        for size in (0, 65537):
            self.assertRaises(ValueError, decode_unix, struct.pack(">I", size))
        self.assertEqual(decode_unix(struct.pack(">I", 65536) + b"{}" + b" " * 65534), ({}, b""))

    def test_gate(self):
        for value in ("1.0", "1.00.0", "1.0.0-rc", "1.0.0+", "2.0.0", "1.0.0+" + "x" * 59, None):
            model = Model()
            model.accept(request("ping"))
            self.assertEqual(model.state, "new")
            self.assertRaises(ValueError, model.accept, request("handshake", ctl_version=value))
            self.assertEqual(model.state, "closed")
        self.assertRaises(ValueError, self.model.accept, request("handshake", ctl_version="1.0.0"))
        self.assertEqual(self.model.state, "ready")

    def test_envelope(self):
        for value in (None, 0, 2**60, "example"):
            self.model.accept(dict(request("ping"), id=value))
        for value in (True, 1.5, {}, []):
            self.assertRaises(ValueError, self.model.accept, dict(request("ping"), id=value))
        self.assertRaises(ValueError, self.model.accept, request("catalog"))

    def test_subscription(self):
        auth = {"token": "fiction", "character": "Example"}
        self.assertRaises(ValueError, self.model.accept, request("subscribe", auth=auth, events=[]))
        sub = request("subscribe", auth=auth, groups=["nav"])
        self.model.accept(sub)
        self.model.accept(request("ping"))
        self.assertRaises(ValueError, self.model.accept, sub)
        self.assertEqual(self.model.state, "subscribed")

    def test_batch(self):
        test = self.model.batch_eligibility
        self.assertEqual(test(["get_direction", "answer_prompt"]), [True, False])
        self.assertTrue(all(test(["get_direction"] * 16)))
        for names in ([], ["get_direction"] * 17):
            self.assertRaises(ValueError, test, names)

    def test_methods(self):
        methods = RPC["methods"]
        self.assertEqual(set(methods), {"handshake", "ping", "pair", "catalog", "call", "subscribe",
                                        "control_status", "control_claim", "control_renew", "control_release"})
        for name, row in methods.items():
            self.assertFalse(set(row["required"]) & set(row["optional"]))
            self.assertEqual("auth" in row["required"], name not in {"ping", "handshake", "pair"})
        self.assertEqual(set(RPC["states"]["ready"]), methods.keys() - {"handshake"})
        self.assertEqual(set(RPC["states"]["subscribed"]), methods.keys() - {"handshake", "subscribe"})
        for ttl in (4, 121, True, 60.0):
            self.assertRaises(ValueError, self.model.accept,
                              request("control_renew", auth={}, control={}, ttl_seconds=ttl))
        status = methods["control_status"]["result"]
        self.assertEqual(methods["control_claim"]["result"], status + ["lease"])
        for name in ("control_renew", "control_release"):
            self.assertEqual(methods[name]["result"], status)


if __name__ == "__main__":
    unittest.main()
