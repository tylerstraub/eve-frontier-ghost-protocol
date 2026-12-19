# Inside the local JSON-RPC connection

[Direct client guide](direct-client.md) · [Transport overview](transport.md) · [Machine-readable contract](../data/3869583-rpc.json) · [Offline example](../examples/rpc.py)

**Stillness 3869583 · Static implementation evidence.** This describes the game end of a local connection. The companion speaks [MCP](mcp.md) to a host and acts as a client of this separate interface. MCP initialization, tool names, tool errors and character selection belong to the outer interface. No live pipe or companion exchange was used to derive this contract.

The ten methods below account for the version gate, the ping fast path and the dispatcher routes in this build. A command name belongs inside `call`. A publisher sends a separate `event` notification. A change in the command count need not change the method set.

## Frames and discovery

The registry advertises schema 1, instance ID, process ID, endpoint, start and heartbeat times, root and character, system and ship identity fields. A live update can include `game_tick_at`. Treat all records as private. A 2 s heartbeat and 30 s staleness threshold describe discovery, separately from connection idle time. See [health](health.md).

| Selected transport | Message boundary | Limits in this implementation |
| --- | --- | --- |
| Windows named pipe, `pipe_name` | Duplex message mode. Receive one message and write one encoded frame per bounded write. | Request up to 65,536 bytes. No general Windows reply ceiling inferred from the event limit. |
| Linux or macOS Unix socket, `socket_path` | Four-byte unsigned big-endian payload byte count followed by exactly that many bytes. Zero length is rejected. | Request up to 65,536 bytes, outgoing payload up to 1,048,576 bytes. |

These are implementation branches. The Windows game running under a compatibility layer can still select Windows pipes. Presence of Unix code does not establish a supported native release. The transport selects local access controls independently of in-game permission. Check player consent and local access rules for both companion and [direct clients](direct-client.md).

The frame body is UTF-8 JSON. There is no stdio line delimiter in this framing. Outgoing serialization uses compact separators and rejects non-finite numbers. Integers with magnitude above 9,007,199,254,740,991 become decimal strings recursively, except for the top-level reply ID. Preserve strings exactly. See [decoding](decoding.md).

## Connection state

| Starting state | Input | Outcome |
| --- | --- | --- |
| New | Recognized ping with ID | Health reply, still new |
| New | Valid handshake | Ready |
| New | Missing, malformed or incompatible negotiation, including an initial batch | Protocol mismatch and close after reply on the admitted dispatcher path |
| Ready | Successful subscribe | Subscribed after the acknowledgement |
| Ready or subscribed | Second handshake | Invalid request |
| Subscribed | Second subscribe | Invalid request |
| Ready or subscribed | Other successful eligible request | Same connection state |
| Any | Transport shutdown or loss | Discard connection state. Negotiate again on a new connection. |

Authorization, the writer lease and an outstanding operation have separate lifetimes. A successful handshake grants no scopes. A successful pairing does not remove the need to authenticate later requests. The JSON state table describes successful single requests only. A protocol mismatch, an admission failure and a transport close are distinct outcomes.

The listener allows 16 connections and closes excess connections at admission. Before subscription the default idle window is 30 s between requests. Waiting for completion is separate. The normal poll interval is 250 ms and the write timeout is 5 s. The subscribed loop waits on a wakeup with a 50 ms interval and uses its own shutdown checks. These are implementation defaults, not response deadlines.

## Envelope and negotiation

Supply `jsonrpc` equal to `"2.0"`, a string `method`, an object `params` when present and a distinct string `id`. Integer and null IDs are accepted. Booleans, fractional numbers and containers fail the ID check. The envelope checker reads known keys while several method handlers reject extra parameter keys. Omission differs from explicit null. A missing ID can still allow work to run while suppressing the result. Invalid requests and protocol mismatches can still produce errors. Never infer that silence means cancellation.

Synthetic first request and success, shown as separate frame bodies.

```json
{"jsonrpc":"2.0","id":"h1","method":"handshake","params":{"ctl_version":"1.0.0"}}
```

```json
{"jsonrpc":"2.0","id":"h1","result":{"protocol":1}}
```

The handshake requires an ID and exactly one parameter. The version string is at most 64 characters. It contains three dot-separated decimal components, each zero or 1–9 digits with a nonzero first digit. An optional plus sign introduces one or more dot-separated identifiers of ASCII letters, digits or hyphens. There is no separate prerelease suffix. Only major 1 matches. The example version illustrates the grammar and makes no claim about the bundled executable's version.

**Ping** has an independent path before ordinary dispatch. It recognizes the literal quoted ping name in the frame, validates the parsed version, method and ID, and accepts absent params or an empty object. A failed fast-path check falls through to dispatch. A valid ping consumes admission budget and can answer before handshake. Success contains `pong: true`, `queued` (bridge backlog) and `game_tick_age` (seconds rounded to three decimals or null). It cannot establish authorization or world entry.

## Parameters and results

The [JSON file](../data/3869583-rpc.json) gives required and optional parameter names, result keys, nested objects, numeric limits, error families and transitions. Keys are unordered. A null result descriptor for `call` means command-specific output. Object lists describe fields read or produced by the indicated path. They do not impose a closed schema on future replies.

### Pairing and identity

`pair` accepts only `program`, `character` and optional `scopes`. The program is a string of 1–100 characters excluding Unicode control characters and line or paragraph separators. Character is a string compared to the active name after lowercasing. Scopes must be a nonempty list of known strings when present. The handler deduplicates and sorts them. Omission requests observe and player. Review [scope and effect](permissions.md) even for default grants.

Pairing can wait for a player. The broker declares a 60 s expiry, 1 s delay before allowing approval and 180 s cooldown after a shown refusal. An existing pending decision can prevent another. The handler rechecks character identity after waiting. A grant returns token, program, character, scopes and a UTC creation string in whole seconds. Keep credentials private. Replacing a grant can invalidate prior access.

All seven protected methods require `params.auth` containing an opaque token and nonempty character string. The dispatcher checks token shape, current character, lowercased name and the character's pairing record. It takes program and scopes from that record. The Ghost path removes wallet scope. Remaining method parameters are checked after removing auth. Revoking a program closes its subscriptions, cancels its prompts and in this build also reaches flight input cleanup. A stale client should stop and recheck consent.

### Catalog, calls and subscriptions

| Method | Parameters besides auth | Successful result |
| --- | --- | --- |
| `catalog` | None | Object with command and event arrays. Command visibility uses the current hidden groups. |
| `call` | String `command`, optional object `arguments` defaulting to {}, optional `control` | The command's own value, including possible pending or conditional results. |
| `subscribe` | Optional `events` and `groups`, each a nonempty list of known strings | Object with `events` containing sorted accepted names. |

The catalog's command rows include `input_schema`, `max_duration_s` and `output`, with conditional `wallet_when`. Event rows include `payload_schema` and `output`. Both carry identity, group, scope, effect and description. Output metadata includes untrusted paths. [Local snapshots](catalog.md) use a different projection.

The call path checks request shape, visibility, granted scope, argument validation and situation requirements before execution. Missing or hidden commands can look alike. Unexpected call parameter keys or a non-object arguments value can yield invalid request. Invalid command arguments can yield invalid params. Integer parameters can accept signed decimal strings. Keep defaults, list bounds, choices and nested untrusted markers from the [specific command](../reference/README.md).

Without selectors the subscription starts from all eligible events. Group selection is filtered by scope. Explicit names outside the grant can fail the request. The acknowledgement contains the union with duplicates removed. The dispatcher has no separate unsubscribe method in this inventory. Reconnect to establish a new selection.

### Writer coordination

| Method | Parameters besides auth | Result |
| --- | --- | --- |
| `control_status` | None | Status |
| `control_claim` | `controller_id`, optional `ttl_seconds` | Status plus private lease |
| `control_renew` | `control`, optional `ttl_seconds` | Status |
| `control_release` | `control` | Status after revocation |

Status contains booleans `required` and `draining`, and `writer` as null or an object with program, controller ID, character ID and remaining seconds. The controller ID starts with an ASCII alphanumeric and may have up to 95 additional ASCII alphanumerics, underscores, dots, colons or hyphens. TTL is an integer from 5 through 120 s, default 60. A control object has exactly `controller_id` and `lease`. For a call, null control is treated as absent. Renewal and release require credentials.

Claim eligibility checks for a non-read command in a granted scope other than observe. A current writer or unfinished work can block a claim. A matching owner and lease are checked for renewal and release. Policy, an active lease and draining can govern mutations. Traffic can extend a matching lease. Expiry or loss of pairing can revoke control. Status is a point-in-time view. An observer should never claim control.

## Scheduling, batches and notifications

The bridge queues ordinary work and pumps requests in order with a declared 8 ms frame budget and 10 ms poll interval. A long operation can exceed that budget. A detached wait frees the bridge to process other connections. The reader still tracks one outstanding request on that connection. Pairing can wait, and [two catalog commands](transport.md#detached-replies-and-event-ordering) declare detached execution. Hangup detection can mark a wait abandoned. A lost reply leaves execution uncertain.

A post-handshake batch has 1–16 elements. A size violation yields one error with null ID. The dispatcher checks each element separately. Only non-detached read calls qualify. Each entry needs its own auth. An unknown command can pass the initial effect check and fail during ordinary routing. A refused element can coexist with successes. Entries with no reply disappear and an empty reply list produces no frame. Admission checks include the outer frame and individual entries, including refused elements. The per-connection limit is 20/s with burst 40. See [batch decoding](decoding.md#batches-of-reads).

After subscription the pending queue carries both event frames and completed request replies. The handler drains it before taking more work and can emit notifications during a wait. Success or error has an ID. A pushed message has method `event`, no ID and params containing `event`, `time` and `payload`. Time is publisher wall time. Preserve payload trust markers. A notification over 1 MiB fails publication. Queue overflow at the 256-message or 4 MiB capacity clears pending messages and closes the subscription. Replies can be lost too. [Reconcile state](events.md) after a gap.

## Error interpretation

Ordinary errors use `error.code` (integer), `error.message` (display text) and `error.data.code` (category), with optional `data.detail`. The emergency bridge fallback can be less informative. Check the [full category map](../data/3869583-rpc.json) before classifying a failure.

| Code | Interpretation and possible detail |
| --- | --- |
| −32700 | Malformed UTF-8 or JSON after negotiation. Shares the invalid request category. |
| −32600 | Envelope, repeated negotiation, subscription or batch violation. Look for reason. |
| −32601 | Unknown method or command. A command can have suggestions. |
| −32602 | Parameter or argument validation. Look for param, reason and applicable constraints. |
| −32603 | Internal failure or result encoding failure. State may already have changed. |
| −32000 | Game refusal, no character, ship outside space or an outstanding question. Preserve reason separately. |
| −32001 | Character, pairing, scope or writer-control refusal. Pairing reasons include cooldown, competing prompt, character change, caller departure, stopped and denied or expired request. |
| −32002 | Connection rate and burst or program limit per minute. |
| −32003 | Missing or incompatible handshake. Detail can identify the client protocol, supplied version and which side needs updating. |

## Limits of the evidence

Across 3847335, 3849587, 3856649, 3862672 and 3869583 the reviewed method names, numeric limits and error categories match. The consent and service paths changed in 3862672, including flight input cleanup. All 29 tracked RPC modules match between 3862672 and 3869583. The companion binary also changed. Stable game-side routes cannot establish how a specific companion pools connections, caches catalogs, maps errors or implements waits. The [3856649 MCP observations](mcp.md) remain separate. No claim here establishes live timing, feature availability, server acceptance, exhaustive command results or delivery of [chat_message](events.md). The [synthetic checks](../examples/rpc.py) exercise selected rules without opening a transport.

## Validate a decoded message

Use the [Draft 2020-12 schema](../data/3869583-rpc.schema.json) for canonical frames. Select `$defs.request`, `batch`, `reply` or `notification` when direction is known. After correlating a success by ID, validate its result against the method's definition, for example `$defs.ping_result`. The generic success envelope cannot infer which method ran. The call result remains open. The batch list projects eligible reads from the static catalog.

The schema cannot enforce connection state, raw byte limits, unique IDs, command arguments, permission, validity of opaque credentials or actual event visibility. JSON Schema can treat 1.0 as an integer where the runtime distinguishes the decoded type. A malformed request or an emergency fallback may be outside these canonical shapes. Keep unexpected messages for local classification only and avoid logging private fields.

## Comparing the MCP surface

The [separate companion experiment](companion-rpc.md) exercised these interfaces against an offline mock. It observed concrete request sequences without a real grant. The table below describes the earlier live evidence.

These are semantic correspondences between the [3856649 observations](observer-3856649.md#paired-mcp-discovery) and the 3869583 dispatcher. They do not assert a particular trace or number of round trips.

| Outer operation | Closest local operation | Remaining question |
| --- | --- | --- |
| MCP initialize or ping | Independent handshake or ping | Whether any game connection was needed at all |
| find_commands, describe_command | catalog | Cache lifetime, filtering and ranking |
| call_command | call | The outer name and params correspond to command and arguments. Character routing and credentials belong to the companion. |
| wait_for_event | subscribe, possibly call | Ordering, timeout, cancellation and resubscription |
| use_character | Instance and pairing selection | How selection persists across concurrent calls |
| pilot_task, pilot_task_status, pilot_task_stop | No matching top-level game RPC in this inventory | Task execution and orchestration |

A command result and an MCP tool result can have different wrappers. An MCP error can occur before any game request reaches the dispatcher.

### Companion evidence

In all five pinned Windows executables, static inspection found adjacent names for the writer methods, the JSON-RPC envelope and the command and arguments pair. The handshake version key illustrates a limit of plain string searches. There were zero contiguous ASCII matches for `ctl_version` but three matching sequences per executable that construct the key with overlapping writes. The [synthetic pipe experiment](companion-rpc.md) separately confirmed the version parameter in requests from all five companions. These static findings support shared vocabulary. They leave actual serialization order, reachability and behavior in a particular MCP session open.
