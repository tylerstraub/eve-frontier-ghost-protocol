# What goes inside an MCP tool call?

[Tool layouts](mcp.md) · [Machine-readable input schemas](../data/3856649-mcp.json) · [Game command directory](../reference/README.md)

**Observed unpaired · Stillness 3856649 · December 16, 2026.** The bundled Windows companion ran in an isolated prefix using the Wine runtime from Proton Experimental 11.0 (20261209). These are the inputs advertised by `tools/list`. Required fields and limits below describe the advertised schema. Separate [unpaired tool tests](#unpaired-tool-tests) checked local validation. No game was reachable in those tests. For the three additional tools seen with a game, see [paired discovery](observer-3856649.md#paired-mcp-discovery).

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

## Unpaired tool tests

On December 16, 2026 we sent the [19 distinct synthetic cases](../data/3856649-unpaired.json) to the bundled 3856649 executable in ordinary and explicit `--meta` modes. Both used protocol date `2025-06-18`, an isolated Linux network namespace and a disposable Wine prefix with no game. Responses to concurrent requests came back out of order. Match each response by ID. Both modes returned the same classification for each case.

| Per mode | Observation |
| --- | --- |
| 10 invalid inputs | `invalid_params` for cases including absent or mistyped names, an extra search property, empty events, array params, an incorrect nested name and timeout values of −1, 0 and 600.01. |
| 8 requests reached discovery | `no_client` for cases including a ship read, waits of 0.25 and 600 seconds, a nested ship read and an empty name in `describe_command`. Reaching discovery does not establish downstream validity or actual wait duration. |
| 1 selection query | `use_character` with empty arguments returned an empty character list, null current selection and false pinned flag. The dataset calls this `empty_selection`. |

Inspect `result.isError` even on a successful JSON-RPC exchange. In the error cases the first text content block held a JSON object containing `message` and `data.code`. A `no_client` detail can contain a registry directory and character selection. Keep those private. The [offline checker](../examples/unpaired.py) compares only the synthetic inputs and outcome labels against the advertised schemas.

## Recheck on another build

Use a fresh unpaired test environment. Record build, platform and companion mode. Send `initialize`, then `notifications/initialized`, `tools/list` and optionally `ping`. Compare by tool name. The [JSON file](../data/3856649-mcp.json) preserves structural inputs and the two hints, omitting descriptions and session content. Store no raw replies or user data. Record any authenticated test separately.
