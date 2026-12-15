# Reading results without guessing

[Directory](../reference/README.md) · [Result notes in JSON](../data/3847335-notes.json) · [Synthetic example](../examples/observer.py)

**Static evidence · 3847335.** The catalog declares argument types and event payloads. Its output metadata marks untrusted paths. We did not find a general typed command response schema there. The additional keys in this reference come from inspecting the shipped command implementations and their helpers. They are clues for designing and testing a decoder.

| Label | Coverage | Interpretation |
| --- | ---: | --- |
| Return path | 184 commands | One directly returned dictionary shape per line. Different branches can return different fields. |
| Partial result | 108 commands | Selected keys from a helper, a merged dictionary or a conditional response. They may not all occur together. |
| Compatibility | 5 refusal paths plus a caution for delete_crown | A command can be registered even though this build refuses it. |
| Inside | 27 commands | Selected nested keys. `[]` denotes a row in a collection. |
| Possible game errors | 175 commands | Literal reasons found at the command level. Shared checks, game state and server replies can add others. |
| Related names | 202 commands | Other command names mentioned in shipped help, linked for exploration. No implied ordering or permission. |

The first three rows account for all 297 commands, with the extra caution overlapping the partial results. Never assume that every returned key is required, non-null, or the same type across builds. A dispatcher or companion can add information around a result. Preserve unknown fields in memory when comparing versions. Do not post raw responses.

The dispatcher can add [untrusted path metadata](decoding.md) after constructing a result. See [availability](availability.md) for gate failures that happen before the command body runs.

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

Expected counts are `0, 1, 2, 1, None, None, 0`. The first None follows a delivery gap. A later removal cannot establish a complete view. Only the final snapshot establishes an empty scene again. The example also refuses to count a truncated snapshot as complete.

The fixture's `calls`, `stream`, `gap` and `snapshot` wrappers belong to this exercise. It simulates neither authentication nor transport. Its checks cover selected keys and example behavior. A live observer also needs subscription acknowledgement, buffering during refresh, range and category reconciliation and a policy for stale measurements. See [events](events.md).
