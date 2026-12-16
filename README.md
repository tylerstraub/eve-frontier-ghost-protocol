# EVE Frontier · Ghost Protocol

**Unofficial community documentation** for the local interface between EVE Frontier and external tools.

[Browse all commands and events](reference/README.md) · [Start here](docs/start.md) · [Download the JSON index](data/3856649.json) · [Report a correction](CONTRIBUTING.md)

> [!IMPORTANT]
> **Cycle 8 · Stillness 3856649 · December 16, 2026**
> This snapshot describes Windows client declarations. A [live observe-only sweep](docs/observer-3856649.md#extended-read-only-sweep) confirmed 295 visible commands and 44 event declarations. Of 39 reads attempted, 37 succeeded and two returned `not_docked`. Event delivery remains unverified. A declaration can be hidden, disabled or unavailable to your character.

[Find your build and tagged docs](docs/builds.md) · [What changed in 3856649](docs/changes-3856649.md) · [Previous snapshot](data/3847335.json)

The [offline audit](docs/results.md) covers merged replies, nested fields and shared refusal reasons. See [unpaired tool tests](docs/mcp-inputs.md#unpaired-tool-tests) and [remaining live questions](docs/builds.md#what-remains-open).

## What do you want to do?

| Goal | Start with |
| --- | --- |
| Validate MCP inputs and waits | [Argument examples](docs/mcp-inputs.md) · [3856649 tool schemas](data/3856649-mcp.json) |
| Run the Windows companion on Linux | [Native Steam launcher](https://github.com/tylerstraub/eve-frontier-linux/blob/main/guides/ghost-protocol.md) · [Unpaired MCP results](docs/mcp.md#observed-before-pairing) |
| Find an ID or see where a result is used | [Worked examples](docs/lookups.md) · [Read map](reference/reads.md) · [Reverse index](reference/consumers.md) |
| Diagnose a refusal or find the right argument | [Availability](docs/availability.md) and [condition index](reference/conditions.md) |
| Decide whether more results can be fetched | [Truncation and pagination](docs/results.md#truncation-and-pagination) |
| Handle batches, errors and untrusted fields | [Decoding replies and events](docs/decoding.md) |
| Check current state after an event | [All 44 events](reference/reconciliation.md) · [Stale replies and identifiers](docs/freshness.md) |
| Investigate a silent event stream | [Connection health](docs/health.md) |
| Distinguish messages, questions and game decisions | [Player interaction](docs/prompts.md) |
| Decode a result and run a synthetic example | [Return fields and common mistakes](docs/results.md) |
| Choose compact or full MCP tools | [MCP layouts and character selection](docs/mcp.md) |
| Understand Ghosts, Army of One, Swarm and Chista | [Companion architecture](docs/companion.md) |
| Interpret hull shapes and paging | [Collision geometry](docs/geometry.md) |
| Find the companion and understand pairing | [First connection](docs/start.md) |
| Tell what a program can actually do | [Permissions and effects](docs/permissions.md) |
| Build an observer or dashboard | [Five useful reads](docs/observer.md) |
| Locate a landmark or interpret distances | [Coordinates and bearings](docs/space.md) |
| Keep a nearby-object list current | [Events and resynchronization](docs/events.md) |
| Connect an MCP client or interpret RPC errors | [Local transport and troubleshooting](docs/transport.md) |
| Parse the snapshot or check a new build | [Catalog conventions](docs/catalog.md) and [change history](CHANGELOG.md) |

### A useful first question

Which commands are available to this program **right now**? Look up [`available_commands`](reference/api.md#command-available_commands). Its `only_available` option defaults to `false`, so you can see why an operation might be refused. Compare the result with the catalog before exposing tools to an agent.

The snapshot covers **297 commands and 44 events** across 25 groups. Popular starting points include [navigation](reference/nav.md), [ship systems](reference/ship.md), [cargo](reference/cargo.md), [mining](reference/mining.md), [industry](reference/industry.md), [fleet](reference/fleet.md) and [construction](reference/build.md).

> [!WARNING]
> Five commands in the `observe` scope declare an `act` effect, including `answer_prompt`. Check the [exceptions](docs/permissions.md) before building a read-only integration.

This independent project has no affiliation with or endorsement from Fenris Creations. The game, its names and its assets belong to their respective owners. Check the current in-game terms and [official EVE Frontier news](https://evefrontier.com/en/news). This repository distributes no client files, account data or pairing credentials.
