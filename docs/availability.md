# Why is a command unavailable?

[Condition index](../reference/conditions.md) · [Permissions](permissions.md) · [Argument and condition data](../data/3856649-conditions.json)

**Static evidence · 3856649.** A command can be present in the catalog, permitted by the player and still unavailable right now. Even an available command can fail for a particular target.

Start with [available_commands](../reference/api.md#command-available_commands) and leave `only_available` false. Find the row for the exact name. A missing row, a refusal and a bad argument mean different things.

| Observation | What to check next |
| --- | --- |
| No row | Verify build, selected character, hidden groups, client filters and whether only available rows were requested. |
| `scope_denied` | Compare the requested operation with the actual grant. The client can skip the situation checks for this row. Avoid expanding permissions just to make a row turn green. |
| A condition failed | Start with the first refusal. Other conditions may still fail once this one clears. |
| `available` is true | Check the actual arguments, current IDs, target, resource state and conditional wallet requirements. |
| Previously available, now refused | Refresh after ship, system, fleet, fitting or permission changes. The dispatch path checks the live context again. |

## How to interpret situation

The implementation caches repeated context reads and condition outcomes within a single availability query. It checks each eligible row in declared order and stops that row at the first refusal. The `situation` object contains booleans for checks that were reached. Treat a missing key as **unknown**. Another command can cause a key to appear even when this row stopped earlier.

For example, [list_nearby](../reference/nav.md#command-list_nearby) requires `SPACE`. Its situation key is `in_space`. [get_flight_input](../reference/nav.md#command-get_flight_input) requires `SHIP`, whose key is `ship`. Having a ship ID does not guarantee a corresponding object in the local simulation. Even with that object present, [list_landmarks](../reference/nav.md#command-list_landmarks) can be waiting for `system_loaded` after a jump.

The [condition index](../reference/conditions.md) maps all 51 declared checks back to their 207 commands. The condition names in capitals are reference labels. The situation keys are the expected response spelling. The same reason can have different causes, so match the row and its conditions together.

For [deploy](../reference/ship.md#command-deploy), a matching ability can still be on `cooldown` or report `empty`. Check the reason actually returned. Several providers with different failures can yield `none_ready`.

### Worked example

The following fictional excerpt illustrates one possible transition.

```json
{
  "situation": {"ship": true, "in_space": true, "system_loaded": false},
  "commands": [
    {"name": "list_landmarks", "group": "nav", "scope": "observe",
     "available": false, "reason": "system_loading", "message": "Example only"}
  ]
}
```

A reasonable observer holds its old landmark list as stale and waits to confirm the system. It cannot infer a fault in pairing or a lack of nearby objects. Do not assume these two top-level fields exhaust the result. The client can attach `player_accepted_terms` metadata when present. Leave account-related metadata private.

## Five distinctions that matter

- **Fitted versus ready.** `fits:` checks for a matching ability. `module:` and `command:` checks also consider usability. If several modules qualify, a single ready one may satisfy the check. The particular ID you choose could still be unavailable. [list_abilities](../reference/ship.md#command-list_abilities) provides module-level context.
- **Same reason versus mixed reasons.** When no candidate is ready, a common reason can be reported directly. Mixed failures can produce `none_ready` with per-module details. A missing provider can give `no_module`.
- **Warp versus alignment.** [NOT_WARPING](../reference/conditions.md#not_warping) and [NOT_IN_WARP](../reference/conditions.md#not_in_warp) use different checks. Also check for `warp_replaced` before interpreting a missing warp option.
- **Docking versus cargo access.** The broader docking check can pass during docking. A [dock hold](../reference/conditions.md#dock_hold) depends on the hold or service offered at the point.
- **Visible versus executable.** The hardpoint and four Nest operations called out in [result notes](results.md) have constant refusal checks in this build. Polling them faster will not help.

## Choosing arguments

In the directory, **Reads for** links an argument to read commands mentioned in its parameter documentation. These links can indicate an ID source, coordinate frame, unit or related value. They are not guaranteed conversions. Verify the returned field and the current scope before using it. The set is intentionally limited to reads. Some references to actions and generic wording are omitted.

For instance, [get_direction](../reference/nav.md#command-get_direction) expects a `ball_id` from a current contact, while [get_structure_details](../reference/build.md#command-get_structure_details) refers to an `item_id` from owned structures. Both are integers. Their namespaces differ. Keep [large IDs](catalog.md) exact.

### Zero is a real choice

Never fill unspecified numeric arguments with zero globally. The documented meaning depends on the command and sometimes on another field.

| Argument | Meaning of zero |
| --- | --- |
| `get_jump_drive_range.solar_system_id` | Return range without evaluating a destination. |
| `get_system_map.solar_system_id` | Use the current system. |
| `list_known_systems.max_jumps` | Remove the jump limit. |
| `get_collision_shapes.ball_id` | Query the area instead of one object. |
| `take_from_dock.item_id` | Select everything. |
| `set_gate_destination.solar_system_id` | Clear the destination. This field is required. |

Check both the table default and the note beneath it. Omitting an optional field with a zero default can have the same consequence as supplying zero.
