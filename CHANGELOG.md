# Change history

## 2026-12-18 · Stillness 3869583

Updated the [reference](reference/README.md), wire schema and examples for [3869583](docs/builds.md#what-we-checked). The reviewed game API matches 3862672. The [companion handshake](docs/companion-rpc.md) now reports `1.0.0+613`. Earlier snapshots remain available.

## 2026-12-17 · Independent client documentation

Added the [direct JSON-RPC walkthrough](docs/direct-client.md) and five checked synthetic sessions covering all ten local methods, mixed batch outcomes, interleaved notifications and failures. No live independent client is claimed.

## 2026-12-17 · Offline companion observations

[Four companion builds](docs/companion-rpc.md) were tested against a synthetic Windows pipe server. The observed combined waits could return an event written before the nested call replied. The game-side declarations are unchanged.

## 2026-12-17 · Game-side JSON-RPC

Added the [3862672 wire contract](docs/rpc.md), machine-readable method and error tables, and synthetic checks for negotiation, framing, batches and subscriptions. The MCP observations retain their original builds.

## 2026-12-17 · Static evidence and lookup refinements

Added [return path summaries](docs/results.md#compare-return-paths) and annotated four delegated refusals on 3862672. Expanded the [chat event review](docs/events.md#producer-coverage-and-cast-history) across four builds. The declarations and live observations are unchanged.

## 2026-12-17 · Stillness 3862672

Added the [Sigils comparison](docs/changes-3862672.md), pilot takeover warning and [eleven-command Chista table](docs/companion.md#chista-command-access). The declared catalog is stable. Previous observations and snapshots retain their build numbers.

## 2026-12-16 · Offline lookups for developers and agents

Added a [build-aware lookup](data/README.md#query-one-record), [agent guide](AGENTS.md) and regression tests across both reviewed editions. The command and event snapshots are unchanged.

## 2026-12-16 · Extended observer sweep on Stillness 3856649

Recorded [37 successful reads and two docking refusals](docs/observer-3856649.md#extended-read-only-sweep), optional module placement fields, two identifier cross-checks and passive waits with capped and uncapped nearby samples. Event delivery remains open.

## 2026-12-16 · Stillness 3856649 result and refusal review

Added 120 nested field entries across 19 commands, including job progress, cargo containers and throttle state. Documented pending container moves, prompt policy refusals, deployment cooldown and additional shared helper reasons. The [decoder guide](docs/results.md#how-to-read-the-field-counts) explains the counts and limits. This static supplement leaves the tagged edition, client declarations and live sample unchanged.

## 2026-12-16 · Live observer on Stillness 3856649

Compared the [visible catalog and eight read results](docs/observer-3856649.md) with the static index. Recorded compact MCP discovery and a passive timeout. No action or event delivery was tested.

## 2026-12-16 · Stillness 3856649 offline audit

Traced all 108 [partial replies](docs/results.md), expanded nested coverage to 314 paths in 154 commands and separated shared helper reasons from command-specific evidence. Cross-checked [untrusted paths](docs/decoding.md#check-paths-before-selecting-fields), [cast history and producer references](docs/events.md#producer-coverage-and-cast-history), [detached replies](docs/transport.md#detached-replies-and-event-ordering), settings and the Chista bridge. Recorded [19 unpaired tool cases](docs/mcp-inputs.md#unpaired-tool-tests) in each of two modes. No live session was used.

## 2026-12-16 · Cast report interpretation

Traced [landing categories](docs/changes-3856649.md#cast-results) through the 3856649 report builder and cockpit banner. A Locus landing gets a distinct arrival title. Even a broken cast can report `destination`. Added the [effect breakdown](docs/builds.md#what-remains-open) for partial result notes.

## 2026-12-16 · Client build editions

Added [build identification, coverage and archived editions](docs/builds.md). Compared the 3856649 companion in six unpaired sessions against the earlier [MCP inputs](docs/mcp-inputs.md). The five advertised input schemas and two documented hints matched across both builds.

## 2026-12-16 · Stillness 3856649

Added [cast arrival reporting and migration notes](docs/changes-3856649.md), fractional kg transfers, module readback and revised refusal diagnostics. The [static index](data/3856649.json) covers 297 commands and 44 events. Preserved the [3847335 baseline](data/3847335.json) and its separate unpaired MCP observations.

## 2026-12-15 · Observed MCP inputs

Published [five unpaired input schemas](data/3847335-mcp.json) and [examples](docs/mcp-inputs.md) covering nested calls, wait bounds, approval hints and four initialization dates. No tools were called.

## 2026-12-15 · Unpaired companion under Proton

Recorded [runtime observations](docs/mcp.md#observed-before-pairing) for both MCP modes and linked the [native Steam launcher](https://github.com/tylerstraub/eve-frontier-linux/blob/main/guides/ghost-protocol.md). No game session or pairing was used.

## 2026-12-15 · Offline observer corrections

Fixed a mock lookup that matched floating-point IDs to integer samples. Both [observer examples](docs/results.md#try-a-mock-observer) now share checks for ambiguous IDs and incomplete snapshots.

## 2026-12-15 · Metadata coverage for 3847335

Cross-checked command templates against result notes and added a [nested array example](docs/decoding.md#check-paths-before-selecting-fields) showing how filtering can change marker addresses.

## 2026-12-15 · Observer argument checks and partial results

The [offline checker](examples/arguments.py) now exercises the guide inputs and rejects invalid types, missing fields, out-of-range filters and commands outside the observer subset. Compared [continuation options](docs/results.md#truncation-and-pagination) for six reads that can report truncation.

## 2026-12-15 · Event reconciliation for 3847335

Reviewed all events and added [proposed follow-up checks](reference/reconciliation.md) for 39 of them and an [offline stale-reply example](docs/freshness.md). Candidate fields come from static notes. No live timing or delivery claims.

## 2026-12-15 · Read lookups for 3847335

Added a [map of all 105 reads](reference/reads.md), a [reverse index](reference/consumers.md) of 251 argument references and [three worked examples](docs/lookups.md). Derived from the existing static data. Live field compatibility remains open.

## 2026-12-15 · Availability and response handling for 3847335

Mapped 51 [conditions](reference/conditions.md) across 207 commands, linked 241 arguments to related reads and added 60 usage notes. Added [batch and metadata checks](docs/decoding.md), [connection diagnostics](docs/health.md) and [player interaction guidance](docs/prompts.md). Static evidence and fictional examples only.

## 2026-12-15 · Results and integration notes for 3847335

Added [return paths, partial fields and refusal notes](docs/results.md), explanations for all 43 event triggers, a synthetic observer, [MCP layout guidance](docs/mcp.md), [companion architecture](docs/companion.md) and [collision geometry](docs/geometry.md). The original input snapshot is unchanged. Examples and tests are offline. Live verification remains open.

## 2026-12-15 · Stillness 3847335

First community snapshot for Cycle 8. [297 commands and 43 events](reference/README.md) with field types, defaults, constraints, permission and effect labels. Includes proposed observation workflows, spatial calculations, event recovery and guidance on sharing findings safely.

Evidence level **static**. Live catalog comparison, platform compatibility, pairing, delivery and gameplay remain open. See [contributing](CONTRIBUTING.md) for the next checks.
