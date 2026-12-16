# What goes inside an MCP tool call?

[Tool layouts](mcp.md) · [Machine-readable input schemas](../data/3856649-mcp.json) · [Game command directory](../reference/README.md)

**Observed unpaired · Stillness 3856649 · December 16, 2026.** The bundled Windows companion ran in an isolated prefix using the Wine runtime from Proton Experimental 11.0 (20261209). These are the inputs advertised by `tools/list`. No tool was invoked. Required fields and limits below describe the advertised schema. Actual runtime validation and game results remain open.

## Three version numbers

The Windows client build was `3856649`. The MCP server identified itself as `ghostprotocol` version `1.0.0`. The MCP protocol date is negotiated independently. In separate initializations, the server returned each requested date below and answered MCP `ping` with an empty result object.

| Requested and returned | Companion mode |
|---|---|
| `2024-11-05` | Ordinary stdio |
| `2025-03-26` | Ordinary stdio |
| `2025-06-18` | Ordinary stdio, `--meta` and `--groups nav` separately |
| `2025-11-25` | Ordinary stdio |

The server advertised a `tools` capability. A successful MCP ping establishes that the companion answered. It gives no evidence about a game tick or the [game connection](health.md). Returning a protocol date does not establish full conformance.

## Arguments and approval hints

All five outer argument objects reject extra properties **in the schema**. Fields are strings unless a different type appears below. An empty required column means that the object can be empty at the schema level.

| Tool | Required | Optional | Read-only hint | Destructive hint |
|---|---|---|---|---|
| `find_commands` | — | `group`, `query` | true | false |
| `describe_command` | `name` | — | true | false |
| `call_command` | `name` | `character`, `params` object | false | true |
| `wait_for_event` | `events` string array, `timeout_s` number | `character`, `call` object | false | true |
| `use_character` | — | `character` | false | false |

The names, input schemas and hints matched across the four sessions and a separate comparison of ordinary and explicit `--meta` mode at `2025-06-18`. The group filter left the outer tools unchanged. Its effect on the game command list remains untested.

## A wait can include an action

The `events` array requires at least one string. The timeout is in seconds and must satisfy **0 < timeout_s ≤ 600**. No integer restriction appears. For a passive wait, omit `call`. A host that only permits observation should reject any nested call unless it separately reviews the inner operation.

These fictional examples show only the tool arguments. They omit the surrounding MCP envelope.

**call_command** uses `name` for the command.

```json
{"name":"get_ship_state","params":{}}
```

**wait_for_event** can wait without issuing a command.

```json
{"events":["object_added","object_removed"],"timeout_s":15}
```

**wait_for_event** with a nested call uses `command` inside `call`. The optional `character` goes on the outer object. The nested object allows only `command` and optional `params`.

```json
{"character":"Example","events":["object_added"],"timeout_s":15,"call":{"command":"get_ship_state","params":{}}}
```

The last example illustrates nesting. A state read does not cause an arrival. See [wait timing](mcp.md#waits-have-boundaries) before interpreting a timeout. Neither form of `params` declares individual game arguments, so validate those separately against the selected command. Approval hints alone cannot enforce a [read-only policy](permissions.md).

## Recheck on another build

Use a fresh unpaired test environment. Record build, platform and companion mode. Send `initialize`, then `notifications/initialized`, `tools/list` and optionally `ping`. Compare by tool name. The [JSON file](../data/3856649-mcp.json) preserves structural inputs and the two hints, omitting descriptions and session content. Store no raw replies or user data. Record any authenticated test separately.
