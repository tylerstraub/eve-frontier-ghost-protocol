# When the connection looks healthy but data stops

[Home](../README.md) · [Events](events.md) · [Decoding](decoding.md)

**Static evidence · 3862672.** The game has separate paths for discovery, ping, ordinary command handling and periodic event producers. One can be healthy while another is stalled. No recovery timing below has been measured in a live session.

## Four checks, four different questions

| Check | Evidence it can provide | What remains uncertain |
| --- | --- | --- |
| Instance discovery | A client advertised itself. The registry heartbeat interval is 2 seconds and the declared stale threshold is 30 seconds. | A record can outlive an interrupted process. Never assume the old character or system is still current. |
| Ping | A transport handler can answer. The game constructs a result with `pong`, `queued` and `game_tick_age`. | This reply can be produced outside the normal command queue. It does not prove game progress or a usable world session. |
| Authorized read | A successful fresh read gives stronger evidence of command processing. | Another character, object or subsystem can still be unavailable. |
| Expected event | One type of notification reached this observer during a known change. | Other producers, delivery intervals and completeness remain unproven. |

The local registry can carry a wall-clock estimate called `game_tick_at`. The ping result uses an **age** in seconds and can report null before the first tick. `queued` counts pending entries in the command bridge. It is distinct from the event backlog. These are implementation fields. A particular CLI or MCP host may not expose them. Avoid logging registry entries.

## How to reason about silence

1. **Confirm routing.** Check the selected character privately and verify the acknowledged event names. An empty selection object requests the broad eligible set. An explicit empty list is rejected. Named events outside the grant can fail, while broad selections are scope-filtered.
2. **Compare fresh reads.** A successful ping with growing tick age or a persistent queue suggests the observer should reduce load and mark data stale. No universal cutoff has been measured. A single sample is weak evidence.
3. **Check the event definition.** Near objects already present at system entry can be omitted. An alignment that never becomes a warp produces no warp start. Threshold-based events can remain quiet while the state stays unchanged.
4. **Look for a mismatch.** If a known change repeatedly appears in fresh snapshots without its expected notification, keep the discrepancy. The ticker catches an exception from an individual source and can disable that source for the service lifetime while continuing to tick others. A healthy overall tick does not exclude a failed watcher. Silence alone cannot diagnose this.
5. **Recover conservatively.** On a delivery gap, discard assumptions about continuity. Re-establish the subscription and take a fresh snapshot. A new subscription alone may not restore a disabled producer. Never automatically repeat an action to manufacture a missing event.

A useful public report includes the build, platform, event name, whether subscription was acknowledged, which state change was independently visible and whether other event families were still arriving. Leave out identifiers, location, chat and raw output.
