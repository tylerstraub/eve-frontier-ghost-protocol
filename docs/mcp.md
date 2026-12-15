# Choosing an MCP tool layout

[Home](../README.md) · [Local transport](transport.md) · [Permissions](permissions.md) · [Ghosts and Chista](companion.md)

**Static evidence · 3847335.** These options appear in the Windows companion's embedded help. We have not observed an MCP session. Check the locally installed help and inspect the actual tools advertised by your server.

## Why you might see five tools instead of hundreds

The companion describes both a full layout, where individual commands appear as tools, and a compact layout, where tools search and call the catalog. A short tool list alone does not mean most of the game is unavailable.

| Layout | What to expect | Trade-off |
| --- | --- | --- |
| Compact, advertised as `mcp --meta` | Discover commands on demand. Integration help names the five tools below. | Fewer initial definitions. More lookups before a first call. |
| Full, advertised via `connect --full` | One tool per exposed command. | More definitions for the host to handle. Group selection can narrow the list. |

The help includes both a three-tool description and a five-tool description. Treat the five as a checklist, not a guaranteed count. A client may also offer additional management tools. The command directory counts game declarations, not MCP tools.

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

The shipped tool description allows an optional call inside `wait_for_event`. It describes only events **after that call finishes** as eligible. An event during the call can therefore be missed. A failed call ends the wait. A timeout cannot establish that the action failed. If no character or call is specified, a wait can span multiple characters. Check the event source.

Use an independent subscription and fresh state when a transient event matters. Do not assume that a fleet supervisor cursor provides replay for a regular subscription.

## Inspect before configuring

From the companion directory, local help is the first check.

```powershell
.\ghostprotocol.exe mcp --help
.\ghostprotocol.exe connect --help
```

The help advertises `connect --print json` and formats for TOML and VS Code. Review generated settings privately. An ordinary connect operation can edit application configuration. Tool layout, group filtering, application approval and in-game permission are separate choices.
