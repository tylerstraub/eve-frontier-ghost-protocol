# Reading results without guessing

[Directory](../reference/README.md) · [Result notes in JSON](../data/3869583-notes.json) · [Synthetic example](../examples/observer.py)

**Static evidence · 3869583.** The catalog declares argument types and event payloads. Its output metadata marks untrusted paths. We did not find a general typed command response schema there. The additional keys in this reference come from inspecting the shipped command implementations and their helpers. They are clues for designing and testing a decoder.

| Label | Coverage | Interpretation |
| --- | ---: | --- |
| Return path | 184 commands | One directly returned dictionary shape per line. Different branches can return different fields. |
| Partial result | 108 commands | Reviewed helper, merge and conditional paths. Each summary explains how the command builds its result. The listed keys can come from different branches. |
| Compatibility | 5 refusal paths plus a caution for delete_crown | A command can be registered even though this build refuses it. |
| Inside | 163 commands | 338 selected nested paths. `[]` denotes a collection element and `*` a variable property name. |
| Possible game errors | 176 commands | Selected literal reasons in a command or a reviewed branch. |
| Shared helper reasons | 203 commands | Candidate reasons from shared routines. See [refusal evidence](#refusal-evidence). |
| Related names | 202 commands | Other command names mentioned in shipped help, linked for exploration. No implied ordering or permission. |

The first three rows account for all 297 commands, with the extra caution overlapping the partial results. The other labels can overlap. A total of 258 commands have a recorded reason or a candidate from a helper. Never assume that every returned key is required, non-null, or the same type across builds. A dispatcher or companion can add information around a result. Preserve unknown fields in memory when comparing versions. Do not post raw responses.

The dispatcher can add [untrusted path metadata](decoding.md) after constructing a result. See [availability](availability.md) for gate failures that happen before the command body runs.

## How to read the field counts

For 3869583 the notes list **1,411 top-level keys** and **1,582 nested fields**. Count a top-level key once per command across all return variants. Count a nested field once per command and parent path. For example, `job.makes[].quantity` and `job.consumed[].quantity` count separately. The 338 paths in the table count parent locations, such as `job.makes[]`.

These are unions across possible branches. The static review followed literal dictionaries, list construction, merges, callbacks and selected state carried between method calls. It cannot establish which branches ran together or which fields survived transport. The [3856649 live observer sample](observer-3856649.md#extended-read-only-sweep) covers 37 successful reads and two refusals.

### Compare return paths

Twelve commands in the 3869583 notes have multiple documented key sets. The offline lookup summarizes their intersection and differences in `static.key_set_summary`. For example, [cast_commit](../reference/nav.md#command-cast_commit) includes `committed` and `charge_s` in all three listed shapes. Only one includes `static_id`. Another combines `pending` with `off_deg`. Read the original `key_sets` to see which fields occur together. Check `conditional_keys` separately for other additions. Even a common field can be absent from a refusal.

### Examples for decoders

| Result | What to check |
| --- | --- |
| [Container move](../reference/cargo.md#command-move_to_container) | A reply can include `pending` and `message`. Refresh [cargo](../reference/cargo.md#command-list_cargo) before considering another move. A split can change the stack ID. |
| [Pause](../reference/industry.md#command-pause_job), [resume](../reference/industry.md#command-resume_job) or [stop](../reference/industry.md#command-stop_job) | Check that `job` is an object before reading its state. Keep `consumed[]` and `makes[]` separate. Match by job ID before comparing progress. |
| [Throttle](../reference/nav.md#command-set_throttle) | Compare `requested_fraction` with `state.speed_fraction` when present. A sampled state does not predict the next tick. |
| [Wallet transactions](../reference/wallet.md#command-list_wallet_transactions) | The client constructs an internal sort key named `_when`. Its presence on the wire is unverified. Do not require it or assume a timestamp unit. |
| [Flight input](../reference/nav.md#command-get_flight_input) | Guidance can include a blocker report and information from an earlier ending. Do not treat them as simultaneous observations. |

## Refusal evidence

A reason listed under a command can depend on a particular input, state or earlier check. The separate **shared helper** lists come from following references to functions in the command module, shared helpers, imported routines and selected game context methods. They include literal reasons from alternate branches of those functions. For example, link and unlink use the same selection logic. A particular operation may never reach the opposite branch. Use these lists for diagnosis only. Neither list covers every server refusal, dynamically assembled reason or availability check.

Of 334 documented command and reason pairs on 3869583, 330 have direct evidence. Four have reviewed delegated paths. Kit validation raises `no_deploy_kit` or `not_the_kit` for `get_cast_quote`. For `preview_recipe` and `start_job`, a helper returns the `no_run` error and its caller raises it. These four pairs are already included in `game_errors`. The annotations describe static paths. They do not establish which inputs trigger a live refusal.

For compatibility refusals, a helper can reject the current context before the fixed refusal is reached. None of these notes establishes a successful path.

A **reason prefix** is incomplete. For example, [activate_module](../reference/combat.md#command-activate_module) can append a command name to `use_`. Preserve the complete reason. Error details and success fields belong to different envelopes. See [decoding](decoding.md) before selecting fields.

## What a merged reply can tell you

- [Fleet changes](../reference/fleet.md#command-create_squad) can return the current wing and squad tree alongside progress flags. A roster alone cannot confirm settlement.
- [Character sheet](../reference/shell.md#command-get_character_sheet) can return memory records, while [progression](../reference/shell.md#command-ascend) summarizes memories as counts. Keep null distinct from zero.
- [Recipe previews](../reference/industry.md#command-preview_recipe) and [job starts](../reference/industry.md#command-start_job) share input draws and yield fields. A started job can also report a reduced run count.
- [Module activation](../reference/combat.md#command-activate_module) can add fields to a base dictionary after construction. Check for `held`, `active` and `note` independently. The return paths describe local construction. The wire response may include other fields.

## Four cases worth testing

1. **Missing versus false.** [get_jump_drive_range](../reference/nav.md#command-get_jump_drive_range) can return just `range_ly`. With a destination, look for `distance_ly` and `in_range` as well. An omitted flag means no determination was supplied. Explicit false answers the question.
2. **Issued versus finished.** [fly_to](../reference/nav.md#command-fly_to) can report `issued` before the ship moves. [get_flight_input](../reference/nav.md#command-get_flight_input) has a `guided` record with the current flight and the last ending. Check the target and fresh state before drawing conclusions. A previous ending can belong to another flight.
3. **Progress versus attachment.** [get_dock_status](../reference/nav.md#command-get_dock_status) distinguishes a committed plan, magnetic capture and the docked flag. Inspect the latter for actual attachment. After a disconnect, re-read the state before taking any further action.
4. **Removed versus temporarily unavailable.** [list_hardpoints](../reference/ship.md#command-list_hardpoints) has an explicit removed error. See [list_exterior_spots](../reference/ship.md#command-list_exterior_spots). By contrast, `system_loading` is a reason to wait and check again.

## Try a mock observer

Run from the repository root with Python 3.10 or newer.

```sh
python3 examples/observer.py
```

The local [fixture](../examples/observer.json) invents a small scene. Two contacts have adjacent IDs beyond the safe JavaScript integer range. Both have a withheld item ID. A reader using floating-point IDs or using item ID as the key could collapse them into one contact.

Expected counts are `0, 1, 2, 1, None, None, 0`. The first None follows a delivery gap. A later removal cannot establish a complete view. Only the final snapshot establishes an empty scene again. Both offline observers require an explicit boolean false for `truncated`. Missing, null or numeric zero leaves coverage unknown. They also reject duplicate contact IDs in a snapshot, including an integer and its equivalent decimal string. The mock lookup checks arguments before matching samples because Python treats `42.0` and `42` as equal.

The fixture's `calls`, `stream`, `gap` and `snapshot` wrappers belong to this exercise. It simulates neither authentication nor transport. Its checks cover selected keys and example behavior. A live observer also needs subscription acknowledgement, buffering during refresh, range and category reconciliation and a policy for stale measurements. See [events](events.md).

## Truncation and pagination

Six reads have a top-level `truncated` field in the static result notes. Their inputs support different recovery strategies. A missing flag in a partial result leaves coverage unknown.

| Read | Continuation evidence | Conservative handling |
|---|---|---|
| [list_overview](../reference/nav.md#command-list_overview) | `offset` and `limit` inputs, with `offset`, `total` and `objects` in the result | Keep filters and ordering fixed. Check returned offset and progress. Moving objects can produce gaps or duplicates. |
| [list_cast_targets](../reference/nav.md#command-list_cast_targets) | `offset` input, with `count` and `targets` in the result | The client counts the entire target list, then returns up to 60 targets starting at offset. Advance by the number received. Stop on an empty page or when truncation clears. |
| [get_collision_shapes](../reference/nav.md#command-get_collision_shapes) | Dedicated `next_skip_triangles` for a single object | Follow the [geometry instructions](geometry.md). Never advance by counting objects. |
| [list_nearby](../reference/nav.md#command-list_nearby) | Radius and filters only | Narrow the query and label its coverage. Two capped subsets can overlap or miss objects. |
| [read_dapp_page](../reference/chain.md#command-read_dapp_page) | Only `ball_id` is declared | Treat text as an incomplete excerpt. There is no declared page or byte offset. |
| [get_chain_account](../reference/chain.md#command-get_chain_account) | No inputs | Keep the response private. An omitted entry cannot prove absence. |

A `limit` alone also gives no way to request the next slice. [Known systems](../reference/nav.md#command-list_known_systems) returns `total_matching` and accepts a limit up to 25. [Wallet transactions](../reference/wallet.md#command-list_wallet_transactions) returns `total` and accepts up to 500. Changing the month changes the time window. The current rolling 30 days and the previous calendar month can overlap.

### Why counts can agree while the list is wrong

Imagine two overview pages of two rows each. At first the order is A, B, C, D. You read A and B. Then A leaves and E arrives. The order becomes B, C, D, E. Offset 2 now returns D and E. You have four distinct IDs, both totals read four, and C was never observed. Deduplication alone cannot repair this. For a changing list, show when each page was sampled and refresh important individual contacts before relying on them.
