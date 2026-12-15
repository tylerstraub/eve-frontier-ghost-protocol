# Local transport and troubleshooting

[Home](../README.md) · [First connection](start.md) · [Catalog conventions](catalog.md)

See [choosing an MCP tool layout](mcp.md) for the distinction between a small discovery interface and individually exposed tools.

## Two ways to reach the same game

The bundled companion advertises a CLI and an MCP server over standard input and output. The Windows game exposes a per-instance named pipe. These are distinct interfaces.

```text
Terminal  ── CLI ────┐
                     ├── ghostprotocol.exe ── local pipe ── game client
MCP host ── stdio ───┘
```

The advertised MCP argument pattern is `mcp --program <NAME>`. Use the approved program name and the matching installation. Confirm it with `mcp --help` before adding an MCP server. Inspect every tool your MCP host would automatically approve. A remote relay or public listener is unnecessary for this design. No fixed HTTP endpoint was identified.

The Windows registry of running instances uses JSON files under `%LOCALAPPDATA%\frontier-client-api\registry`. This is a directory, distinct from the Windows Registry. The pipe name follows `\\.\pipe\frontier_client_api_<pid>_<suffix>`. Let the companion discover it. Instance records can contain personal data. Never publish them.

## The local RPC vocabulary

| Method | Role in this build |
| --- | --- |
| `handshake` | JSON-RPC 2.0 with `ctl_version`, protocol major 1. |
| `ping` | Connection-level check. Does not establish world entry. |
| `pair` | Request a program and character grant from the player. |
| `catalog` | Authenticated list of command and event definitions. |
| `call` | Invoke a command with an arguments object. |
| `subscribe` | Select events or groups. Check the acknowledged list. One subscription per connection. |
| `control_status`, `control_claim`, `control_renew`, `control_release` | Writer coordination. See [permissions](permissions.md). |

The implementation declares a connection rate of 20 requests/s with a burst of 40, a 64 KiB request limit and 16 connections. Individual operations can have lower limits. Start well below these values. They are implementation details, not a service guarantee.

For batches of up to 16 read calls and the structure of individual failures, see [decoding](decoding.md). A successful ping can be independent of ordinary command processing. See [connection health](health.md).

## Troubleshooting by symptom

| Symptom | Check first |
| --- | --- |
| No client listed | Game running, correct installation and user session, terms, feature availability, external programs setting. On Proton check the prefix. |
| Multiple clients | Select the intended character or PID explicitly. |
| Pairing popup missing | Check for a pending prompt, recent refusal, wrong client or disabled feature. Avoid repeated requests. |
| Catalog command missing | Verify the build and feature flags. The ghosts group can be hidden when Ghost Access is unavailable. |
| Command present but refused | Inspect `available_commands`, granted scope, character and current situation. |
| `system_loading` or `session_changing` | Let the transition settle. Refresh identity and state. |
| `unknown_object` | Refresh object IDs in the current system. |
| `too_soon` or rate limit | Respect any wait hint and reduce the request rate. |
| Stream closed | Check for a slow consumer. [Resubscribe and reconcile](events.md). |
| Timeout after an action | Inspect current state before retrying. The action may already have happened. |

JSON-RPC errors include −32700 parse, −32600 request, −32601 method, −32602 parameters and −32603 internal error. This build also declares −32000 game, −32001 consent, −32002 rate limiting and −32003 protocol errors. Record the numeric code and sanitized reason separately.
