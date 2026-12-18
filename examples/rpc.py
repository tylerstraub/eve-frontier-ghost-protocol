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

    def test_synthetic_sessions(self):
        examples = json.loads((ROOT / "data/3862672-rpc-examples.json").read_text())
        self.assertEqual((examples["build"], examples["evidence"]), (RPC["build"], "synthetic"))
        sessions = examples["sessions"]
        self.assertEqual(set(sessions), {"observer", "reconnected", "batch", "version_error", "writer_shapes"})
        guide = (ROOT / "docs/direct-client.md").read_text()
        seen = set()
        for name, frames in sessions.items():
            self.assertIn(f"`{name}`", guide)
            model = Model()
            pending = {}
            for frame in frames:
                self.assertEqual(len(frame), 1)
                direction, body = next(iter(frame.items()))
                self.assertIn(direction, ("send", "receive"))
                batch = isinstance(body, list)
                messages = body if batch else [body]
                if direction == "send":
                    self.assertFalse(pending)
                    self.assertLessEqual(len(json.dumps(body).encode()), LIMIT["request_bytes"])
                    if batch:
                        self.assertTrue(all(m["method"] == "call" for m in messages))
                        self.assertTrue(all(model.batch_eligibility([m["params"]["command"] for m in messages])))
                for msg in messages:
                    self.assertEqual(msg["jsonrpc"], RPC["jsonrpc"])
                    if direction == "send":
                        method = msg["method"]
                        seen.add(method)
                        self.assertNotIn(msg["id"], pending)
                        pending[msg["id"]] = method
                        if name == "version_error":
                            self.assertRaisesRegex(ValueError, "version", model.accept, msg)
                            self.assertEqual(model.state, "closed")
                        else:
                            model.accept(msg)
                        params = msg.get("params", {})
                        if "auth" in params:
                            self.assertEqual(set(params["auth"]), set(RPC["objects"]["auth"]))
                            role = "writer" if name == "writer_shapes" else "observer"
                            self.assertEqual(params["auth"], {"character": "Example", "token": f"<fictional-{role}>"})
                        if method == "call":
                            row = COMMANDS[params["command"]]
                            self.assertEqual((row["scope"], row["effect"]), ("observe", "read"))
                        if "control" in params:
                            self.assertEqual(params["control"], {"controller_id": "example", "lease": "<fictional-lease>"})
                    elif "method" in msg:
                        self.assertEqual(model.state, "subscribed")
                        self.assertEqual(msg["method"], RPC["notification_method"])
                        self.assertNotIn("id", msg)
                        self.assertEqual(pending, {"d": "call"})
                    else:
                        method = pending.pop(msg["id"])
                        self.assertNotEqual("result" in msg, "error" in msg)
                        if "error" in msg:
                            error = msg["error"]
                            self.assertIn(error["data"]["code"], RPC["errors"][str(error["code"])])
                        elif method != "call":
                            self.assertEqual(set(msg["result"]), set(RPC["methods"][method]["result"]))
                if batch and direction == "receive":
                    self.assertFalse(pending)
                    self.assertEqual(sum("error" in m for m in messages), 1)
            self.assertFalse(pending)
        self.assertEqual(seen, RPC["methods"].keys())

    def test_observer_walkthrough(self):
        frames = json.loads((ROOT / "data/3862672-rpc-examples.json").read_text())["sessions"]["observer"]
        requests = {f["send"]["id"]: f["send"] for f in frames if "send" in f}
        results = {r["id"]: r["result"] for f in frames if "receive" in f
                   for r in [f["receive"]] if "result" in r}
        guide = (ROOT / "docs/direct-client.md").read_text()
        self.assertEqual(json.loads(re.search(r"```json\n(.*?)\n```", guide, re.S)[1]), requests["d"])
        self.assertEqual(requests["p"]["params"]["scopes"], ["observe"])
        self.assertEqual(results["p"]["scopes"], ["observe"])
        self.assertEqual(results["p"]["token"], requests["c"]["params"]["auth"]["token"])
        entries = json.loads((ROOT / "data/3862672.json").read_text())["entries"]
        snapshot = {(row["kind"], row["name"]): row for row in entries}
        for kind in ("command", "event"):
            for row in results["c"][kind + "s"]:
                actual = snapshot[kind, row["name"]]
                for field in ("scope", "effect", "group"):
                    self.assertEqual(row[field], actual[field])
                schema = row["input_schema" if kind == "command" else "payload_schema"]
                self.assertEqual(schema["properties"].keys(), actual["fields"].keys())
        self.assertEqual(results["a"]["commands"][0]["name"], requests["d"]["params"]["command"])
        self.assertIs(results["a"]["commands"][0]["available"], True)
        self.assertEqual(requests["s"]["params"]["events"], results["s"]["events"])
        self.assertIs(results["d"]["docked"], False)
        self.assertIs(results["fresh"]["docked"], True)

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
