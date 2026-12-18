"""Project the reviewed contract into a JSON Schema of canonical messages."""
import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


def ref(name):
    return {"$ref": "#/$defs/" + name}


def array(item, minimum=0):
    return {"type": "array", "items": item, "minItems": minimum}


def obj(props, required=None, closed=False):
    result = {"type": "object", "properties": props, "required": list(props if required is None else required)}
    if closed:
        result["additionalProperties"] = False
    return result


def schema(build):
    rpc = json.loads((DATA / f"{build}-rpc.json").read_text())
    entries = json.loads((DATA / f"{build}.json").read_text())["entries"]
    if rpc["build"] != build or rpc["evidence"] != "static":
        raise ValueError("RPC build or evidence mismatch")
    limit = rpc["limits"]
    string, number, boolean = ({"type": kind} for kind in ("string", "number", "boolean"))
    opaque = {**string, "minLength": 1}
    names = array(string, 1)
    version = {"const": rpc["jsonrpc"]}
    identifier = {"type": ["string", "integer", "null"]}
    controller = {**string, "pattern": "^[A-Za-z0-9][A-Za-z0-9_.:-]{0,95}$"}
    objects = rpc["objects"]
    defs = {}

    def shape(key, props, closed=False):
        if set(props) != set(objects[key]):
            raise ValueError("Review " + key)
        defs[key] = obj(props, closed=closed)

    shape("auth", {"token": opaque, "character": opaque})
    shape("control", {"controller_id": controller, "lease": opaque}, True)
    shape("writer", {"program": string, "controller_id": controller, "seconds_left": number,
                     "character_id": {"type": ["integer", "string"]}})
    shape("event", {"event": string, "time": number, "payload": {"type": "object"}})
    shape("notification", {"jsonrpc": version, "method": {"const": rpc["notification_method"]},
                           "params": ref("event")}, True)
    shape("success", {"jsonrpc": version, "id": identifier, "result": {}}, True)
    shape("failure", {"jsonrpc": version, "id": identifier, "error": ref("error")}, True)
    categories = [{"properties": {"code": {"const": int(code)},
                                  "data": {"properties": {"code": {"enum": labels}}}}}
                  for code, labels in rpc["errors"].items()]
    shape("error", {"code": {"type": "integer"}, "message": string, "data": obj({"code": string})})
    defs["error"]["oneOf"] = categories
    shared = {k: string for k in ("name", "group", "description", "scope", "effect")}
    shared["output"] = obj({"untrusted": array(string)})
    shape("command_entry", {**shared, "max_duration_s": {}, "input_schema": {"type": "object"}})
    shape("event_entry", {**shared, "payload_schema": {"type": "object"}})
    component = "(?:0|[1-9][0-9]{0,8})"
    params = {
        "ctl_version": {**string, "maxLength": limit["version_characters"],
                        "pattern": rf"^{rpc['protocol']}\.{component}\.{component}(?:\+[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*)?$"},
        "program": {**opaque, "maxLength": limit["program_characters"],
                    "pattern": r"^[^\u0000-\u001f\u007f-\u009f\u2028\u2029]+$"},
        "character": string, "scopes": array({"enum": rpc["scopes"]}, 1),
        "auth": ref("auth"), "control": ref("control"), "controller_id": controller,
        "ttl_seconds": {"type": "integer", "minimum": limit["ttl_min_s"], "maximum": limit["ttl_max_s"]},
        "command": string, "arguments": {"type": "object"}, "events": names, "groups": names,
    }
    status = {"required": boolean, "writer": {"anyOf": [ref("writer"), {"type": "null"}]}, "draining": boolean}
    results = {
        "handshake": {"protocol": {"const": rpc["protocol"]}},
        "ping": {"pong": {"const": True}, "queued": {"type": "integer"}, "game_tick_age": {"type": ["number", "null"]}},
        "pair": {"token": opaque, "character": string, "program": string, "scopes": array(string), "created": string},
        "catalog": {"commands": array(ref("command_entry")), "events": array(ref("event_entry"))},
        "subscribe": {"events": array(string)}, "control_status": status, "control_renew": status,
        "control_release": status, "control_claim": {**status, "lease": opaque},
    }
    for method, row in rpc["methods"].items():
        props = {key: params[key] for key in row["required"] + row["optional"]}
        if method == "call":
            props["control"] = {"anyOf": [ref("control"), {"type": "null"}]}
        envelope = {"jsonrpc": version, "id": identifier, "method": {"const": method},
                    "params": obj(props, row["required"], True)}
        required = ["jsonrpc", "method"]
        if method in ("ping", "handshake"):
            required.append("id")
        if row["required"]:
            required.append("params")
        defs[method] = obj(envelope, required)
        if method == "call":
            defs["call_result"] = {}
        else:
            if set(row["result"]) != results[method].keys():
                raise ValueError("Review result for " + method)
            defs[method + "_result"] = obj(results[method])
    reads = sorted(e["name"] for e in entries if e["kind"] == "command" and e["effect"] == "read"
                   and not e.get("detached"))
    defs["read"] = {"allOf": [ref("call"), {"properties": {"params": {"properties": {"command": {"enum": reads}}}}}]}
    defs["batch"] = {**array(ref("read"), 1), "maxItems": limit["batch"]}
    defs["reply"] = {"oneOf": [ref("success"), ref("failure")]}
    defs["request"] = {"oneOf": [ref(k) for k in rpc["methods"]]}
    return {"$schema": "https://json-schema.org/draft/2020-12/schema",
            "title": f"Ghost Protocol {build} canonical local messages",
            "oneOf": [ref("request"), ref("reply"), ref("notification"), ref("batch"),
                      {**array(ref("reply"), 1), "maxItems": limit["batch"]}], "$defs": defs}


def render(build):
    return json.dumps(schema(build), indent=2, ensure_ascii=False) + "\n"
