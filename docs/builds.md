# Find the documentation for your client

[Home](../README.md) · [Build numbers and SHA-256 fingerprints](../data/builds.json) · [Change history](../CHANGELOG.md)

Open `start.ini` beside `code.ccp` in the Stillness installation you use. Read the numeric `build` value. All five Windows builds below report `version = 20.04`. The companion's MCP server version and negotiated protocol date also cannot identify the game build.

From that directory in PowerShell, these read-only checks show the build and the two file hashes you can compare with the index.

```powershell
Select-String -Path .\start.ini -Pattern '^\s*build\s*='
Get-FileHash -Algorithm SHA256 -Path .\code.ccp, .\bin64\ghostprotocol.exe
```

## Client editions

| Stillness build | Documentation | Declared commands / events | Companion |
| --- | --- | --- | --- |
| 3869583 | [Current snapshot](../data/3869583.json) · [Wire schema](../data/3869583-rpc.schema.json) | 297 / 44 | [Synthetic client tests](companion-rpc.md) |
| 3862672 | [client-3862672](https://github.com/tylerstraub/eve-frontier-ghost-protocol/tree/client-3862672) · [Snapshot](../data/3862672.json) · [Changes](changes-3862672.md) | 297 / 44 | [Synthetic client tests](companion-rpc.md) |
| 3856649 | [client-3856649](https://github.com/tylerstraub/eve-frontier-ghost-protocol/tree/client-3856649) · [Snapshot](../data/3856649.json) · [Changes](changes-3856649.md) | 297 / 44 | [Unpaired schemas](../data/3856649-mcp.json) |
| 3849587 | Comparison only. The client API bytecode matched 3847335 after excluding headers. | No separate snapshot | [Synthetic client tests](companion-rpc.md) |
| 3847335 | [client-3847335](https://github.com/tylerstraub/eve-frontier-ghost-protocol/tree/client-3847335) · [Snapshot](../data/3847335.json) | 297 / 43 | [Unpaired schemas](../data/3847335-mcp.json) |

Each annotated Git tag preserves a reviewed edition of the entire repository, including its generated reference and examples. The earlier tag predates this index. Use `main` for subsequent corrections. If your build is missing or a hash differs, treat the nearest edition as a comparison point and check the live catalog before relying on it.

## What we checked

On December 18, 2026 we compared 3869583 with 3862672. All 297 commands, 44 events and 610 declared fields match. We found no changes in the reviewed API implementation, [result paths](results.md) or [wire contract](rpc.md). The same 43 events have producer references. Delivery of `chat_message` remains unresolved.

The Windows companion changed from `1.0.0+570` to `1.0.0+613` in the handshake. The [isolated tests](companion-rpc.md) matched the earlier routing, connection reuse, waits and error handling in the cases exercised. These tests used fictional clients. The [live observer results](observer-3856649.md) still describe 3856649.

On December 17 we verified the 3862672 declarations against the new snapshot. All 610 fields match 3856649. The `client-3862672` edition includes the [direct JSON-RPC guide](direct-client.md), [wire schema](../data/3862672-rpc.schema.json) and [synthetic exchanges](../data/3862672-rpc-examples.json).

On December 16, 2026 we compared the 3847335 and 3856649 snapshots with the shipped Windows command and event declarations. We checked names, groups, scopes, effects, field names, types and defaults, excluding injected caller context. The 3856649 snapshot has 610 input and event fields. The [companion checks](mcp-inputs.md#unpaired-tool-tests) cover discovery, local input validation and empty-selection behavior in an isolated environment.

The `client-3856649` tag preserves the initial edition. Later corrections on main include the [cast report interpretation](changes-3856649.md#cast-results), [helper and nested result review](results.md), [producer coverage](events.md#producer-coverage-and-cast-history) and [live observer findings](observer-3856649.md).

## What remains open

| Question | Evidence still needed |
| --- | --- |
| How does visibility vary across pilots? | One observer saw 295 commands and 44 events. Compare visibility, scopes and availability across sessions. Record feature flags and game state where known. |
| Which result fields are present in practice? | [Result notes](results.md) trace 108 merged or conditional results and 338 nested paths across the reference. Of the 108 commands, 30 declare read under observe, 64 declare act and 14 declare value. Compare success, pending and refusal branches with observed keys. A missing key differs from a null value. |
| Does a landing report belong to the current cast? | Compare event timing with status across a system change and reconnect. The payload has no cast ID. The [landing categories](changes-3856649.md#cast-results) describe outcomes without identifying the cast. |
| Which MCP behaviors remain open? | One paired character returned eight tools, read results and a passive timeout. The [synthetic client tests](companion-rpc.md) cover controlled event ordering, reconnects and routing. Live delivery and switching between paired pilots remain open. |
| What changed outside the API? | Cockpit behavior is based on [patch notes](changes-3856649.md). Earlier [settings](start.md) and [fleet and Chista](companion.md) code paths have static coverage. Runtime behavior remains open. |

Report a [sanitized finding](../CONTRIBUTING.md) with the exact build and evidence level. Never upload client files, pairing material or raw session output.
