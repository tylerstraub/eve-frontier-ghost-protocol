# Build directly on Ghost JSON-RPC

[Home](../README.md) · [Wire contract](rpc.md) · [Message examples](../data/3869583-rpc-examples.json) · [Schema](../data/3869583-rpc.schema.json) · [Command and event index](../reference/README.md)

**Stillness 3869583. MCP is optional.** The game implements its own local JSON-RPC 2.0 interface. An independent client can use that interface without hosting MCP or invoking the companion for each request. It must handle local discovery, negotiation, player consent, credentials, request correlation and recovery itself.

The game-side contract is based on static analysis. [Windows companions from five builds](companion-rpc.md) were observed against synthetic clients. The [earlier live observer](observer-3856649.md) used the companion. An independent client has yet to complete a live, authenticated session in this research.

## Start with one observer

Open the [synthetic exchanges](../data/3869583-rpc-examples.json) alongside this page. Each session starts on a distinct connection. Each `send` or `receive` value is **one frame body**. The labels and surrounding file are for the reader. Every name, identifier, token, lease and time in the examples is fictional. Placeholder secrets are deliberately unusable. Catalog and command results are abbreviated projections for decoding practice.

| Session | What to check |
| --- | --- |
| `observer` | Initial consent, catalog, availability, subscription and a notification interleaved with a pending read |
| `reconnected` | Fresh negotiation, successful ping and rejected prior grant |
| `batch` | Two independent reads in one frame, one success and one refusal. Assumes an existing grant and previously reviewed reads. |
| `version_error` | Deliberately incompatible first request and terminal protocol error |
| `writer_shapes` | Separate, hypothetical authorized writer. Status, claim, renewal and release only. Exclude these operations from an observer. |

### Bind to one local instance

Check [the build](builds.md) and the game's [terms and external-program setting](start.md). The settings and grant still apply when using the pipe directly. The remaining CLI steps on the first-connection page are for companion users.

On Windows, read the per-instance JSON records under `%LOCALAPPDATA%\frontier-client-api\registry` in the game's user session. A Windows process under Proton can still use this interface. A Linux process outside the game's Wine environment cannot assume that the advertised Windows pipe is a Unix socket.

Use the advertised `pipe_name`. Do not construct an endpoint from a PID. Check that the record belongs to the intended local user and installation, has schema 1 and a recent heartbeat, and identifies the intended instance and character. Stop on stale, missing or ambiguous identity. Recheck after binding and invalidate cached ship and system state on a change. The heartbeat interval is 2 seconds and the declared stale threshold is 30 seconds. Keep registry contents private.

Use a duplex Windows named pipe in message read mode. Write one UTF-8 JSON body per message. Assemble the complete message before decoding, including any continuation reported by the pipe API. No newline or application length prefix is needed on this path. The separate [Unix branch](rpc.md#frames-and-discovery) uses a four-byte big-endian byte count. Its presence in the client does not establish native support on a particular installation.

### Negotiate once per connection

Send the first `observer` frame. Use a compatible version identifying your own client. The synthetic `1.0.0` illustrates the grammar. Require the matching ID and protocol major 1 in the result. This is distinct from the client build, JSON-RPC version and MCP protocol date. On mismatch, close and review compatibility. A successful ping can occur before negotiation.

Use one outstanding request per connection to start. Give each request a unique string ID. Correlate by connection and ID. Limit the complete encoded request to 65,536 bytes. Keep consuming notifications during waits. See [connection state](rpc.md#connection-state) for the idle window and shutdown behavior.

### Obtain or resume a grant

For a new integration, use a distinct program name and ask the player to review the request. The `pair` method accepts program, character and scopes. Request exactly `["observe"]` for this example. Omitting scopes also requests player access. Do not keep prompting after refusal, expiry or an uncertain outcome.

Check the returned program, character and granted scopes. Store the returned opaque token privately in the operating system's credential store, associated with the correct installation, program and character. Keep it out of logs, crash reports, command lines, URLs and model context. Never depend on copying the companion's private state.

If the client already has its own valid grant, skip pairing. Include `params.auth` with character and token on **each** protected request, including every batch entry. A handshake does not sign in the connection. On `not_paired`, stop using that grant and check identity and consent with the operator. Do not automatically pair again. A successful handshake or ping does not make an old grant valid.

### Discover and read

Fetch `catalog` first. Its arrays describe this instance's visible commands and events. Look up command and event names separately. A local snapshot describes declarations, and a catalog can omit feature-dependent commands. Use the live `input_schema` for arguments and the [result notes](results.md) for possible return branches.

For a read-only client, explicitly allowlist commands and require both observe scope and read effect. Check these properties on `available_commands` itself before using it. Call it with `only_available` false and join availability rows by name to the catalog. Require current availability for the intended read. A later refusal is still possible. See [permissions](permissions.md) for five observe-scope actions.

The following is the pending dock read from the fixture. The command name and its arguments go inside `params`.

```json
{"jsonrpc":"2.0","id":"d","method":"call","params":{"auth":{"character":"Example","token":"<fictional-observer>"},"command":"get_dock_status","arguments":{}}}
```

On success decode the reply's `result` directly. There is no MCP content array to unwrap. Preserve missing fields, explicit null, false and decimal strings. Apply [untrusted paths](decoding.md) before filtering fields. For an error, inspect the numeric code, data category and optional detail separately. Treat text as display data.

### Subscribe, reconcile and recover

In the observer example, the client subscribes before its first dock read. Confirm the returned list includes `dock_changed`. There is one subscription per connection. A dedicated subscription connection is an option for busy readers and needs its own handshake.

While request `d` is pending, an ID-less `event` message says the ship is docked. It does not complete request `d`. The subsequent reply says false. Neither arrival order nor the publisher clock settles which state is current. Request `fresh` asks for a new observation. A matching notification alone cannot prove that an operation caused a change.

On disconnect, invalidate the connection, pending IDs and freshness assumptions. Recheck the registry and build, negotiate again, check the grant, refresh visibility and availability, resubscribe and obtain a fresh baseline. No subscription cursor or guaranteed replay was established. A lost response can leave execution uncertain. Never automatically repeat an action based on timeout alone.

## What replaces each MCP convenience?

| Companion operation | Direct client's responsibility |
| --- | --- |
| initialize, tools/list | Negotiate the game protocol and fetch catalog metadata |
| use_character | Select a current instance and the matching authorized identity |
| find_commands, describe_command | Index the catalog locally and invalidate it on session changes |
| call_command | Send `call` with auth, command and arguments |
| wait_for_event | Subscribe, check acknowledgement, demultiplex events and replies, enforce a local deadline and reconcile state |
| Pilot task tools | No matching top-level method in this build. Orchestration belongs to the application. |

For [batches](decoding.md#batches-of-reads), accept partial failure and correlate each entry separately. Only non-detached reads qualify. For a separately authorized writer, review [lease semantics](rpc.md#writer-coordination) and permission checks. The controller lease is distinct from the pairing token. Changes to wallet, flight or other game state are outside this observer walkthrough.

## Check a decoder offline

Run `python3 examples/rpc.py` from the checkout root. The checks use synthetic data only. For another language, load the [Draft 2020-12 schema](../data/3869583-rpc.schema.json) and validate each individual frame body. The incompatible request in `version_error` should fail the canonical schema. Validate its reply normally. After matching a success by ID, validate the result against the corresponding method definition, such as `$defs.catalog_result`. Command results remain command-specific.

A passing decoder demonstrates compatibility with these examples. Before relying on a live implementation, independently verify platform access, initial consent and revocation, character selection, reconnects, timing and actual event delivery on the selected build. See [evidence limits](rpc.md#limits-of-the-evidence).
