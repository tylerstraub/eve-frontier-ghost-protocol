# EVE Frontier · Ghost Protocol

Unofficial, build-specific documentation for developers and coding agents building tools for EVE Frontier.

**Cycle 8 · Stillness 3862672** · 297 commands and 44 events · 25 groups · December 17, 2026

[Sigils 0.8.2.0](docs/changes-3862672.md) changes how pilots take back flight controls. [Chista](docs/companion.md#chista-command-access) now has eleven default commands. See the [offline companion findings](docs/companion-rpc.md) and [live observer evidence](docs/observer-3856649.md) for their respective builds.

[Find your build](docs/builds.md) · [Browse the reference](reference/README.md) · [First connection](docs/start.md) · [Agent guide](AGENTS.md) · [JSON file map](data/README.md)

## Build without MCP

Start with the [direct JSON-RPC client guide](docs/direct-client.md). Follow [five synthetic exchanges](data/3862672-rpc-examples.json) from discovery through consent, reads, subscriptions and recovery. The [wire contract](docs/rpc.md) and [JSON Schema](data/3862672-rpc.schema.json) describe the game interface. Independent live interoperability remains unverified.

## Look up a command or event

From a checkout, use Python 3.10+ to get one JSON record. The tool uses the standard library and works without a game or credentials.

```sh
python3 tools/lookup.py command get_direction
python3 tools/lookup.py event cast_arrived
python3 tools/lookup.py list --kind command --scope observe --effect read
```

The [lookup](data/README.md#query-one-record) defaults to the [current snapshot](data/3862672.json). Put `--build 3856649` before the command to query the [previous edition](data/3856649.json). Keep command and event names separate. Both kinds include `fleet_broadcast`.

You can also search commands and events in your browser with [wakamex’s Ghost Protocol API reference](https://ghost.waka.mx/), an independent community project.

## What the evidence covers

| Evidence | What you can use it for |
| --- | --- |
| [Static declarations](docs/catalog.md) | Input types, defaults, event payloads, scopes and effects by build. |
| [Result notes](docs/results.md) | Possible return branches, nested fields and refusal reasons. |
| [Live observer sweep](docs/observer-3856649.md#extended-read-only-sweep) | One 3856649 session exposed 295 commands and 44 events. Of 39 reads attempted, 37 succeeded and two returned `not_docked`. |
| [Proposed event checks](reference/reconciliation.md) | Candidate reads for checking later state. Delivery and timing remain unverified. |

> [!WARNING]
> Five commands in the `observe` scope declare an `act` effect, including `answer_prompt`. Check [permissions](docs/permissions.md) and [availability](docs/availability.md) before exposing calls to an agent.

## Build an integration

| Goal | Start with |
| --- | --- |
| Find the companion and understand pairing | [First connection](docs/start.md) |
| Tell what a program can actually do | [Permissions and effects](docs/permissions.md) |
| Build an observer or dashboard | [Five useful reads](docs/observer.md) |
| Choose compact or full MCP tools | [MCP layouts and character selection](docs/mcp.md) |
| Connect an MCP client or interpret RPC errors | [Local transport and troubleshooting](docs/transport.md) |
| Understand the game-side JSON-RPC connection | [Wire contract](docs/rpc.md) · [3862672 data](data/3862672-rpc.json) · [Synthetic checks](examples/rpc.py) |
| See which RPCs the Windows companion sends | [Four-build synthetic client experiment](docs/companion-rpc.md) |
| Validate MCP inputs and waits | [Argument examples](docs/mcp-inputs.md) · [3856649 tool schemas](data/3856649-mcp.json) |
| Run the Windows companion on Linux | [Native Steam launcher](https://github.com/tylerstraub/eve-frontier-linux/blob/main/guides/ghost-protocol.md) · [Unpaired MCP results](docs/mcp.md#observed-before-pairing) |
| Understand Ghosts, Army of One, Swarm and Chista | [Companion architecture](docs/companion.md) |

## Decode results and diagnose failures

| Goal | Start with |
| --- | --- |
| Find an ID or see where a result is used | [Worked examples](docs/lookups.md) · [Read map](reference/reads.md) · [Reverse index](reference/consumers.md) |
| Diagnose a refusal or find the right argument | [Availability](docs/availability.md) and [condition index](reference/conditions.md) |
| Decide whether more results can be fetched | [Truncation and pagination](docs/results.md#truncation-and-pagination) |
| Handle batches, errors and untrusted fields | [Decoding replies and events](docs/decoding.md) |
| Decode a result and run a synthetic example | [Return fields and common mistakes](docs/results.md) |
| Investigate a silent event stream | [Connection health](docs/health.md) |
| Distinguish messages, questions and game decisions | [Player interaction](docs/prompts.md) |

## Work with the game world

| Goal | Start with |
| --- | --- |
| Check current state after an event | [All 44 events](reference/reconciliation.md) · [Stale replies and identifiers](docs/freshness.md) |
| Locate a landmark or interpret distances | [Coordinates and bearings](docs/space.md) |
| Keep a nearby-object list current | [Events and resynchronization](docs/events.md) |
| Interpret hull shapes and paging | [Collision geometry](docs/geometry.md) |

## Keep the reference current

Read the [catalog conventions](docs/catalog.md) before comparing editions. For reproducible results, record the client build and Git commit. A tag preserves an initial edition, and main includes later corrections.

[Changes in 3862672](docs/changes-3862672.md) · [Open questions](docs/builds.md#what-remains-open) · [Report a correction](CONTRIBUTING.md) · [Change history](CHANGELOG.md)

This independent project has no affiliation with or endorsement from Fenris Creations. The game, its names and its assets belong to their respective owners. Check the current in-game terms and [official EVE Frontier news](https://evefrontier.com/en/news). This repository distributes no client files, account data or pairing credentials.
