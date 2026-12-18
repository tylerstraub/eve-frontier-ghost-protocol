# Choosing an MCP tool layout

[Home](../README.md) · [Local transport](transport.md) · [Permissions](permissions.md) · [Ghosts and Chista](companion.md)

[Offline companion tests](companion-rpc.md) trace four Windows builds against a synthetic client, including direct and compact tools, command pipe reuse and event timing.

## Observed after pairing

The [live 3856649 check](observer-3856649.md#paired-mcp-discovery) found eight compact tools, including three pilot task tools. The five common schemas matched. A passive wait reported a timeout through the tool error channel.

## Observed before pairing

**December 16, 2026 · Stillness 3856649 · Linux x86-64.** The Windows companion ran alone in a fresh, network-isolated prefix using Wine from Proton Experimental 11.0 (20261209). With no game running inside the test environment, ordinary stdio, explicit meta mode and the nav group filter all advertised the same five tools at protocol date `2025-06-18`. The input schemas and two documented hints matched [3847335](../data/3847335-mcp.json) after omitting descriptions. A later [unpaired tool test](mcp-inputs.md#unpaired-tool-tests) exercised all five names without a game. Local help describes fresh command pipes by default and an opt-in `--reuse-connections` mode. Authenticated reuse remains untested.

**December 15, 2026 · Stillness 3847335 · Linux x86-64.** The bundled Windows companion initialized over standard input and output on both a modified Proton runner and stock Proton Experimental 11.0 (20261209) on one machine. Tests used a disposable prefix, isolated networking and a synthetic game process. The companion had no paired character. No game command was invoked.

Both `mcp --program Example` and `mcp --program Example --meta` negotiated MCP version `2025-06-18` when requested. Each returned the same five names in response to `tools/list` after initialization. This verifies local communication with the companion. These earlier checks used no authenticated game connection.

See the [five input schemas and approval hints](mcp-inputs.md) for required fields, version checks and the difference between a direct and nested call.

Linux users can try the [experimental native Steam guide](https://github.com/tylerstraub/eve-frontier-linux/blob/main/guides/ghost-protocol.md). The direct Steam workflow remains unverified.

## Why you might see five tools instead of hundreds

The companion describes both a full layout, where individual commands appear as tools, and a compact layout, where tools search and call the catalog. A short tool list alone does not mean most of the game is unavailable.

| Layout | What to expect | Trade-off |
| --- | --- | --- |
| Compact, advertised as `mcp --meta` | Discover commands on demand. Integration help names the five tools below. | Fewer initial definitions. More lookups before a first call. |
| Full, advertised via `connect --full` | One tool per exposed command. | More definitions for the host to handle. Group selection can narrow the list. |

The compact help mentions three tools. In the unpaired tests, both modes also returned `use_character` and `wait_for_event`. Treat the table as an observed list for this setup. A paired session or another build may differ. We did not run `connect --full`.

| Tool | Question it answers |
| --- | --- |
| `use_character` | Which paired characters are available and which is current? Selecting one changes the current routing. |
| `find_commands` | Which commands mention these words? A partial match is possible if no command matches every word. |
| `describe_command` | What parameters does this exact command take? Where should its IDs come from? |
| `call_command` | What did this command return for the selected character? |
| `wait_for_event` | Did a matching event arrive during the wait? |

## A first read

1. Confirm the approved program and intended character. A single program name can correspond to more than one running client. Use explicit selection when available.
2. Look for `available_commands` and inspect its live definition. Check for an exact match before using a search result.
3. Inspect [get_ship_state](../reference/nav.md#command-get_ship_state). Confirm the effect is read, scope is observe and no arguments are needed. Show the result locally. Do not send identifiers or coordinates to an unreviewed provider.
4. If an expected tool is missing, check group filters, the actual tool layout and the selected character before requesting additional permissions.

A compact server can route many different commands through the same tool. Automatically approving `call_command` by tool name alone can admit actions. Enforce the allowlist on the inner command, arguments and target as well. [Five observe exceptions](permissions.md) make this especially important.

## Waits have boundaries

The shipped tool description allows an optional call inside `wait_for_event`. It describes only events **after that call finishes** as eligible. In [controlled tests](companion-rpc.md#combined-waits-and-ordering) the companion also returned notifications written before the call reply. Do not rely on a strict boundary or guaranteed delivery. A failed call ends the wait. A timeout cannot establish that the action failed. If no character or call is specified, a wait can span multiple characters. Check the event source.

Use an independent subscription and fresh state when a transient event matters. Do not assume that a fleet supervisor cursor provides replay for a regular subscription.

## Inspect before configuring

From the companion directory, local help is the first check.

```powershell
.\ghostprotocol.exe mcp --help
.\ghostprotocol.exe connect --help
```

The help advertises `connect --print json` and formats for TOML and VS Code. Review generated settings privately. An ordinary connect operation can edit application configuration. Tool layout, group filtering, application approval and in-game permission are separate choices.
