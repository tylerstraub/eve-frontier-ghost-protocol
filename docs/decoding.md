# Decoding replies and events

[Transport](transport.md) · [Results](results.md) · [Offline checks](../examples/decoding.py)

**Static evidence · 3862672.** This describes the local game dispatcher. CLI output and MCP tool results may add wrappers or expose fewer features. No live capture was used.

## Batches of reads

The dispatcher accepts a JSON array of **1 to 16** entries after the handshake. Each entry must be a `call` for a read, with no detached execution. Catalog discovery and event subscriptions are separate operations. We have not established whether a particular MCP host or companion command exposes batching.

- Check the **effect**. Five `observe` commands declare `act` and are ineligible.
- A batch is processed one entry at a time. It cannot provide an atomic snapshot. Include a distinct short string ID on each request and correlate by ID.
- A batch outside the size limit can return a single invalid-request error. Within the limit, one entry can fail while another succeeds. Missing replies must remain unresolved.
- The connection limiter is consulted for the outer frame and again for entries. A batch of 16 valid reads can reach 17 admission checks. Budget for both levels. Batching does not eliminate per-command waits.
- Keep the whole request within the frame limit described in [transport](transport.md). Start with a small read set.

For requests, the implementation expects JSON-RPC 2.0 and object parameters when present. It accepts string, integer or null IDs and rejects booleans. A missing ID can suppress a reply. The reply ID is exempt from the game's large-integer conversion for ordinary result values. A string ID avoids loss of precision in other software.

## Errors have several layers

Synthetic response for an object that is no longer available.

```json
{
  "jsonrpc": "2.0",
  "id": "bearing-7",
  "error": {
    "code": -32000,
    "message": "Example only",
    "data": {"code": "game_error", "detail": {"reason": "unknown_object"}}
  }
}
```

Keep `error.code`, `error.data.code` and optional `error.data.detail.reason` distinct. The numeric family can cover multiple categories. The specific reason can be absent. Some game refusals add a more specific `game_reason`. Avoid parsing prose or copying private detail fields into logs.

| Family | Example data codes | Interpretation |
| --- | --- | --- |
| −32601 | `unknown_command` | Check method, visibility and build. |
| −32602 | `invalid_params` | Inspect the offending parameter and current schema. |
| −32000 | `game_error`, `not_in_space`, `no_character`, `ask_pending` | Check world state or an outstanding player interaction. |
| −32001 | `scope_denied`, `not_paired`, `character_mismatch`, `pairing_refused` | Stop and verify target and consent. |
| −32002 | `rate_limited` | Connection limits reference `rate_per_s` and `burst`. A per-program command limit can report `per_minute`. |
| −32003 | `protocol_mismatch` | Check companion and game version compatibility. |

## Why strict payload validation can fail

The catalog's `output.untrusted` contains path **templates**. A command can return an extra `untrusted` list containing concrete paths relative to its result. The event publisher adds the equivalent list inside `params.payload` **after** validating declared fields. The static snapshot marks 77 commands and 12 events. An application that rejects all extra fields too early can discard a valid message.

For example, [list_nearby](../reference/nav.md#command-list_nearby) declares `/objects/*/name`. A result containing two named rows can include `/objects/0/name` and `/objects/1/name`. A wildcard expands over list elements. Missing fields contribute no path. A present null field can still have a path. The marker can be an empty list.

This fictional [notification](../reference/messages.md#event-notification) has two declared strings and one metadata field.

```json
{
  "jsonrpc": "2.0",
  "method": "event",
  "params": {
    "event": "notification",
    "time": 1000.0,
    "payload": {
      "subject": "Example",
      "body": "Fictional display text",
      "untrusted": ["/subject", "/body"]
    }
  }
}
```

Keep the metadata alongside the payload. Separate it before checking declared fields. Flag any other additions for review. A marker identifies data that needs care. Its absence never authorizes treating text as an instruction. This matters even for names, private messages and text returned by another agent.

Run `python3 examples/decoding.py` from the repository root to exercise these cases without a game session.

## Check paths before selecting fields

A decoder that copies only keys from the [result notes](results.md) before resolving metadata can silently discard a marked value. Resolve paths against the original decoded result first. If you build a smaller display model, carry the corresponding trust information along with each selected value. Filtering or sorting an array can change its indexes.

The updated 3862672 notes account for **164 of 190 command path templates** through the final field. The other 26 have two explanations in the shipped client. Four shell commands with fixed refusals declare 16 paths. Five commands using the nest helpers declare both flat and nested templates. Ten of their templates describe the alternate layout.

| Command | Templates for the alternate layout |
|---|---|
| [list_nest](../reference/shell.md#command-list_nest) | `/nest/shells/*/name`, `/nest/active_shell/name` |
| [activate_shell](../reference/shell.md#command-activate_shell) | `/shells/*/name`, `/active_shell/name` |
| [crown_shell](../reference/shell.md#command-crown_shell) | `/shells/*/name`, `/active_shell/name` |
| [store_shell_in_nest](../reference/shell.md#command-store_shell_in_nest) | `/shells/*/name`, `/active_shell/name` |
| [uncrown_shell](../reference/shell.md#command-uncrown_shell) | `/shells/*/name`, `/active_shell/name` |

The read returns a flat snapshot. The four actions wrap it under `nest`. Resolve only paths present in the actual payload. Treat unmarked names as untrusted too. This comparison checks the static shape. It cannot establish what arrived over a connection.

For example, if only the second wing has a squad, its first squad name can be marked `/wings/1/squads/0/name`. Removing the empty wing first changes that address. The offline decoder tests this case and checks the table above against the snapshot. Keep unexpected content untrusted even if a path cannot be resolved.
