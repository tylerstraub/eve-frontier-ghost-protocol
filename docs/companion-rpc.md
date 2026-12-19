# What the companion sent to a synthetic client

[Local wire contract](rpc.md) · [MCP layouts](mcp.md) · [Wait arguments](mcp-inputs.md) · [Event recovery](events.md)

**Offline observation · Windows x86-64 companion on Linux under Proton Experimental 11.0 (20261209).** A disposable, network-isolated Wine prefix contained a fictional registry and message-mode pipe server. The real companion spoke to that server. No game, player, existing prefix, grant or pairing material was present. The fixture advertised one invented command and one invented event. It answered requests without enforcing game authorization.

**An event returned by a combined wait can predate the nested call's reply.** In these tests even a notification written immediately after subscription acknowledgement, before the fixture read the call, could satisfy the wait. Check a fresh state read or an operation-specific identifier before attributing a change to a command.

## Editions

| Client build | Companion version sent in handshake |
| --- | --- |
| 3847335 | 1.0.0+475 |
| 3849587 | 1.0.0+519 |
| 3856649 | 1.0.0+539 |
| 3862672 | 1.0.0+570 |
| 3869583 | 1.0.0+613 |

The observations below concern these fixtures. The real game checks a grant on protected methods. Here the unpaired companion sent an auth object containing only the character name. The mock accepted it to let us examine routing. An unpaired request like this falls outside the [canonical authorized request schema](../data/3869583-rpc.schema.json). The real dispatcher can return `not_paired`. No synthetic success establishes permission.

## One message per pipe write

Each observed request read as one JSON-RPC 2.0 message without a trailing newline. Each new connection started with handshake ID 1 and the corresponding version above. Request IDs were integers increasing by one on that connection. Independent pipes reused the same numbers. Correlate by connection **and** ID.

| CLI operation | Observed sequence on one pipe |
| --- | --- |
| List instances | No pipe request. The registry supplied the instance. |
| Catalog | 1 handshake → 2 catalog |
| Writer status | 1 handshake → 2 catalog → 3 control_status |
| Stream named events | 1 handshake → 2 catalog → 3 subscribe with events |
| Stream a group | 1 handshake → 2 catalog → 3 subscribe with groups |
| Stream broadly | 1 handshake → 2 catalog → 3 subscribe with neither selector |

When the same fixture group and event were specified together, the subscription carried the event selector alone. An unknown event stopped the CLI after catalog lookup with usage exit 2.

The event CLI emitted the notification's params as a JSON line. Closing the first stream after writing a notification produced a fresh handshake, catalog and subscription with the same selector type. The fixture left the replacement stream open until the test deadline. This establishes a reconnect attempt. No replay, exactly-once delivery or bounded recovery time follows from it.

## MCP startup and catalog use

The harness requested MCP date `2025-06-18` over stdio and issued one request at a time. It supplied a fictional program name. The observed tool layout depended on **explicit character selection**, even with only one record.

| Launch selection | RPC during initialization | Advertised layout |
| --- | --- | --- |
| No character, default or meta | None | Five compact tools. A search returned a tool error without opening a pipe. |
| Explicit character, default | Handshake and catalog | Four tools including the fictional command directly |
| Explicit character, meta | Handshake and catalog | Five compact tools including call_command |

The subsequent tools/list produced no new pipe request. In selected meta mode the first empty search fetched a catalog on a new pipe. The following query for the fictional command did not fetch another. Describing that command also needed no new pipe request. These are observations of a short sequence. Cache expiry and invalidation after a real world change remain unknown.

A request to describe a nonexistent command returned a tool error without new traffic. For a wait on an unknown event the direct layout rejected the request locally. The compact layout fetched a catalog before rejecting it. Neither submitted a subscription.

## Two synthetic characters

Two distinct synthetic processes advertised different character names. The companion listed both. With no selector, CLI catalog exited 4 without contacting either pipe. Selecting the second explicitly reached its catalog.

In compact MCP with reuse and no fixed character, listing choices succeeded. Attempts to select either unpaired character or route a call to the second returned tool errors without pipe requests. With the first character fixed at launch, the companion accepted the first selection. It rejected a per-call override and a switch to the second without contacting that pipe. Subsequent calls still reached the first. This tests the unpaired and fixed-character boundaries only. Switching among genuine paired pilots remains open.

## Calls and reuse

Both the direct tool and the compact call tool produced a local `call` with the invented command name and empty arguments. The successful MCP response contained text content without a structuredContent field in this test.

| Sequential operation | Ordinary pipes | With reuse enabled |
| --- | --- | --- |
| First direct call | New handshake, call 2 | New handshake, call 2 |
| Second direct call | New handshake, call 2 | Same pipe, call 3 |
| First compact call after the search | New handshake, call 2 | Search pipe, call 3 |
| Second compact call | New handshake, call 2 | Same pipe, call 4 |

A synthetic consent refusal became an MCP tool error carrying the category `not_paired`. The next successful call used a fresh handshake even in reuse mode. Closing the pipe after receiving a call but before replying also produced a tool error. We saw one call for that request and a fresh connection on the next explicit call. Other failures and other versions can behave differently. Never infer rollback from a lost reply.

## Combined waits and ordering

For each tested layout, with reuse both off and on, a passive wait used a fresh pipe for handshake 1, catalog 2 and subscribe 3. A nested wait added call 4 **on that subscription pipe**. The synthetic server marked each notification with its write phase. It sent a successful acknowledgement first.

| Fixture order after acknowledgement | Outcome |
| --- | --- |
| Event alone in a passive wait | Success with the event marker |
| Event written before reading the nested call, then successful call reply | Success with the early marker |
| Read call, write event, write successful call reply | Success with the intervening marker |
| Write successful call reply, then event | Success with the late marker |
| Write a marker at all three points | The first marker appeared in the returned result |
| Event before a refusal of the nested call | Tool error with the refusal category |
| No event, with or without a successful nested call | Tool error reporting timeout at the requested one-second wait |

This conflicts with a strict reading of the [tool description](mcp.md#waits-have-boundaries) promising only later events. The fixture establishes the order in which it read requests and wrote messages. It cannot determine when the companion scheduled internal work, or when the game would publish any real event. A timeout can follow a successful call. A matching event can be unrelated to it.

## Which error information survived MCP

In compact reuse mode the mock returned one synthetic failure for each of the [20 number and category combinations](../data/3869583-rpc.json). Every case produced an MCP tool error. The numeric code, category, fictional message and a marker in the nested reason were all detectable in the serialized tool result. This check does not promise stable field paths or prove the game can return every error for that particular command. The next call after each failure started with a fresh handshake.

A successful fixture object containing a large decimal string, explicit null and false round-tripped through MCP text content with those types intact. Parse such content as data and keep the [untrusted-field guidance](decoding.md) in effect.

## CLI diagnostics

| Synthetic case | Observed outcome |
| --- | --- |
| Handshake success object with protocol 2 | Exit 6, protocol_mismatch, no catalog request |
| Event notification before the ordinary catalog reply | Catalog returned successfully |
| Reply with another ID before the correct catalog reply | Exit 3, pipe_error |
| Catalog consent refusal | Exit 1, not_paired |
| Unknown group filter | Exit 2, usage after catalog lookup |
| Absent character | Exit 3, no_client and no pipe request |

A case-only difference matched the registry record. In the uppercase trial the companion carried the supplied uppercase spelling into auth. Treat error channels separately. A CLI exit code, an MCP tool error and a JSON-RPC numeric code describe different interfaces.

## Remaining limits

The fixture cannot answer how a real grant, multiple paired pilots, a live event backlog, a slow game tick, platform-native Unix transport or server-side mutation behaves. It exercises one synthetic schema with sequential inputs and controlled replies. It cannot prove arbitrary interoperability or every possible timing. See the [separate live 3856649 observations](observer-3856649.md) for the actual observer session.
