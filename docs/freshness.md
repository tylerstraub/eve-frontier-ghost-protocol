# Can I still use this result?

[Event checks](../reference/reconciliation.md) · [Offline example](../examples/freshness.py) · [Connection diagnostics](health.md)

**Proposed observer policy for 3856649.** The checks below use static field names and fictional timing. The client has no verified snapshot and event ordering guarantee.

## Start with the question

A player sees a lock warning. Five different notifications point to [list_targets](../reference/combat.md#command-list_targets). One fresh read can help answer three independent questions.

| Question | Events | Candidate field |
|---|---|---|
| Who has a lock on me? | `locked_by`, `lock_released` | `targeted_by` |
| Which locks have I acquired? | `target_locked`, `target_lost` | `locked`, with `locking` separate |
| Who is currently attacking? | `attacked_by` | `attacking_me` |

If the lock has already ended, an empty current list and a genuine earlier warning can both be correct. Keep the observation time and the refresh time separate.

The [event table](../reference/reconciliation.md) proposes 18 different reads for 40 events. Four have no direct match identified. Chat history, a past collision, an invitation refusal and a shutdown notice cannot be reconstructed reliably from a later state read. Keep missing history unknown. Avoid persisting chat or other private content.

## Bind observations to their context

| Data | Suggested local key | When to set it aside |
|---|---|---|
| Nearby contact | Session, system visit, query filters and `ball_id` | Jump, disconnect, coverage change or subscription gap. A zero `item_id` can be withheld. |
| Module status | Current ship, fitting revision and `module_id` | Ship replacement, refit or missing module. Check current modules before using an event ID. |
| Job | Module context and `job_id` | New job on the same module. Keep the previous completion separate. |
| Fleet member | Current membership period, fleet and character | Leaving or rejoining. Verify event `char_id` against roster `character_id` before treating them as equivalent. |
| Prompt | Session and `prompt_id` | Closure, lost continuity or a changed set of choices. Never infer an answer. |

These revisions are local bookkeeping. The protocol need not supply counters. Treat a field name as part of the identifier. Equal digits in `type_id`, `item_id` and `ball_id` alone establish no relationship. Preserve decimal strings exactly. A parser that rounded an ID before the application saw it has already lost information.

## A delayed reply after a round trip

1. Start a nearby read in system A. Save a unique local request token with the callback.
2. Jump to B and return to A. Reset the local view on each crossing. Even the same system and ship IDs cannot distinguish the two visits.
3. Accept a current complete result for the new visit. Discard the original reply if it arrives late. Apply the same rule to callbacks still queued from a retired stream.
4. If a relevant change arrives during the current read, mark the view uncertain. Schedule a bounded refresh when appropriate. Continuous changes can keep this conservative policy uncertain indefinitely. Avoid spinning or claiming an exact count.

Run `python3 examples/freshness.py` from the repository root. The example stores only a set of contact IDs for one fixed query. It assumes serialized callbacks, validated event routing and a fresh baseline after context confirmation. Invalidate on a timeout or a lost connection. A complete empty set differs from unknown. A result marked truncated can still support individual observations, but this example refuses to use it as a complete set.

A local token cannot detect a missed jump, delayed upstream data or a failed watcher. Recheck the current ship and system independently. See [events](events.md) for the separate approach of buffering changes and reconciling them against snapshots.
