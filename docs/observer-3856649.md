# Live observer check on Stillness 3856649

[Build index](builds.md) · [Static declarations](../data/3856649.json) · [Observer guide](observer.md)

**Observed December 16, 2026.** One Windows client under Proton on Linux x86-64, in space and unberthed. The game executable, companion and API package matched the reviewed build. The companion discovered one character. We reused an existing observe-only grant and checked availability before issuing individual reads. No new pairing, writer claim, pilot task or gameplay action was part of the check.

## Catalog and permissions

The authenticated catalog exposed **295 of 297 commands and all 44 events**. The two absent commands were [create_ghost](../reference/ghosts.md#command-create_ghost) and [list_ghost_starts](../reference/ghosts.md#command-list_ghost_starts). Both belong to the Ghosts group. This observation cannot tell us why the group was hidden.

All visible entries matched the snapshot projection for name, group, scope, effect, argument or payload schema and untrusted output paths. The comparison also checked command budgets and the presence of conditional wallet requirements. It ignored descriptions, ordering of required fields and the wording of wallet conditions. It did not test response types, detached execution or the availability of every command.

With `only_available` set to false, [available_commands](../reference/api.md#command-available_commands) returned 295 rows. Of these, 188 outside observe reported `scope_denied`. The other 107 used observe. Five of those declare an [action](permissions.md) and were excluded. Of the remaining 102 reads, 95 were marked available at the time. Availability can change between a check and a call.

## Reply fields

### Initial eight reads

The table counts top-level result keys before additional trust metadata. For each read the observed set matched the [recorded field names](../data/3856649-notes.json). A key can be present with a null value. These samples cannot establish a required schema.

| Read | Keys | Observation |
| --- | ---: | --- |
| [available_commands](../reference/api.md#command-available_commands) | 3 | Included the terms acknowledgement. Command rows did not exercise every conditional field. |
| [get_ship_state](../reference/nav.md#command-get_ship_state) | 18 | The reply also carried trust metadata. |
| [get_flight_input](../reference/nav.md#command-get_flight_input) | 13 | The guided record had all six recorded fields. Only two of four possible ending fields appeared. |
| [get_vitals](../reference/ship.md#command-get_vitals) | 28 | The tank and scrambler records matched the documented nested keys. |
| [list_modules](../reference/ship.md#command-list_modules) | 1 | Across module rows we saw all 17 recorded keys, including offline_reason. No module was switched. |
| [get_dock_status](../reference/nav.md#command-get_dock_status) | 7 | Observed without starting a docking approach. |
| [get_cast_status](../reference/nav.md#command-get_cast_status) | 6 | The arrival key was present and null. No landing was tested. |
| [list_landmarks](../reference/nav.md#command-list_landmarks) | 4 | Landmark rows matched the five recorded keys. The reply also carried trust metadata. |

## Extended read-only sweep

A second pass on December 16 used the same build and an existing observe-only grant. The catalog again matched 295 commands and 44 events, with the same two absences. We checked the live scope, effect and availability against an explicit list of reads. No pairing, writer claim, nested action or deliberate world change was needed.

**39 distinct reads attempted, 37 successful and two refused.** This includes the initial eight command names. It covers one ship and system, with 95 observe reads available at the checks. Counts exclude repeat calls.

### Available can still mean refused

Both [get_merge_preview](../reference/nav.md#command-get_merge_preview) and [get_dock_services](../reference/cargo.md#command-get_dock_services) were marked available. Both repeatedly returned `game_error` with `not_docked`. Check the actual reply even when the availability row is green. Rechecking the same state does not resolve a missing docking prerequisite.

### Cross-checks and passive waits

- A landmark identifier from `list_landmarks` matched the returned target from `get_direction` and appeared in the filtered `list_overview` result.
- A module identifier from `list_industry` matched the module in `list_recipes`. No job was started.
- A passive 25-second wait for `object_added` or `object_removed` timed out. The default nearby snapshots before and after had the same set of object IDs, but both were truncated. The sampled ship, system and position matched at the endpoints.
- With `list_nearby.distance` set to 1,000 metres, both snapshots were nonempty and untruncated. Their ID sets matched across a 12-second timeout for the same events. The smaller radius applies to the reads. The event wait had no distance filter. Neither trial proves that no changes occurred between samples or that event delivery works.

### Observed field coverage

The first two count columns show observed keys over the [documented union](results.md#how-to-read-the-field-counts) at [e497122](https://github.com/tylerstraub/eve-frontier-ghost-protocol/commit/e497122d2070b444920f078a6506a860055f48b5). A repeated child key counts once per parent path across all rows. Empty lists, nulls and unselected branches can leave documented fields unseen. A zero denominator means there were no recorded children. Trust metadata is excluded. No unexpected top-level keys appeared.

The extra column counts nested paths outside that union. The availability result includes dynamic situation data. We did not individually classify all 15 additional paths. A follow-up check found 13 situation keys, all known. Module placement supplied nine additional children under `modules[].placement` including `section_id`, `level`, `x`, `y`, `tip_x`, `tip_y`, `facing`, `rotation` and `quarter_turns`. Treat these as observed optional fields. Their presence does not establish a coordinate convention.

| Successful read | Top level | Nested | Extra |
| --- | ---: | ---: | ---: |
| [available_commands](../reference/api.md#command-available_commands) | 3/3 | 6/8 | 15 |
| [get_build_plan](../reference/industry.md#command-get_build_plan) | 5/5 | 4/16 | 0 |
| [get_cast_status](../reference/nav.md#command-get_cast_status) | 6/6 | 0/100 | 0 |
| [get_direction](../reference/nav.md#command-get_direction) | 8/8 | 0/0 | 0 |
| [get_dock_status](../reference/nav.md#command-get_dock_status) | 7/7 | 0/4 | 0 |
| [get_flight_input](../reference/nav.md#command-get_flight_input) | 13/13 | 8/19 | 0 |
| [get_guidance](../reference/objectives.md#command-get_guidance) | 1/1 | 3/3 | 0 |
| [get_jump_drive_range](../reference/nav.md#command-get_jump_drive_range) | 1/4 | 0/0 | 0 |
| [get_render_off](../reference/api.md#command-get_render_off) | 1/1 | 0/0 | 0 |
| [get_route](../reference/nav.md#command-get_route) | 4/4 | 0/4 | 0 |
| [get_ship_state](../reference/nav.md#command-get_ship_state) | 18/18 | 0/0 | 0 |
| [get_ship_stats](../reference/ship.md#command-get_ship_stats) | 1/1 | 6/6 | 0 |
| [get_system_map](../reference/nav.md#command-get_system_map) | 9/9 | 2/2 | 0 |
| [get_temperature](../reference/shell.md#command-get_temperature) | 4/4 | 0/0 | 0 |
| [get_view](../reference/api.md#command-get_view) | 2/2 | 0/0 | 0 |
| [get_vitals](../reference/ship.md#command-get_vitals) | 28/28 | 8/8 | 0 |
| [list_abilities](../reference/ship.md#command-list_abilities) | 2/2 | 18/19 | 0 |
| [list_beacons](../reference/nav.md#command-list_beacons) | 1/1 | 0/6 | 0 |
| [list_build_options](../reference/build.md#command-list_build_options) | 1/1 | 11/11 | 0 |
| [list_cargo](../reference/cargo.md#command-list_cargo) | 2/2 | 6/14 | 0 |
| [list_cast_targets](../reference/nav.md#command-list_cast_targets) | 3/3 | 4/4 | 0 |
| [list_industry](../reference/industry.md#command-list_industry) | 1/1 | 4/22 | 0 |
| [list_keys](../reference/api.md#command-list_keys) | 1/1 | 5/5 | 0 |
| [list_landmarks](../reference/nav.md#command-list_landmarks) | 4/4 | 5/5 | 0 |
| [list_markers](../reference/objectives.md#command-list_markers) | 1/1 | 6/7 | 0 |
| [list_module_links](../reference/ship.md#command-list_module_links) | 1/1 | 12/13 | 0 |
| [list_modules](../reference/ship.md#command-list_modules) | 1/1 | 23/23 | 9 |
| [list_nearby](../reference/nav.md#command-list_nearby) | 4/4 | 12/14 | 0 |
| [list_objectives](../reference/objectives.md#command-list_objectives) | 3/3 | 13/13 | 0 |
| [list_overview](../reference/nav.md#command-list_overview) | 5/5 | 10/11 | 0 |
| [list_recipes](../reference/industry.md#command-list_recipes) | 2/2 | 19/32 | 0 |
| [list_sections](../reference/ship.md#command-list_sections) | 5/5 | 12/15 | 0 |
| [list_ships](../reference/nav.md#command-list_ships) | 2/2 | 14/14 | 0 |
| [list_signatures](../reference/scan.md#command-list_signatures) | 1/1 | 0/7 | 0 |
| [list_sites](../reference/nav.md#command-list_sites) | 3/3 | 3/3 | 0 |
| [list_targets](../reference/combat.md#command-list_targets) | 6/6 | 0/4 | 0 |
| [list_visible_structures](../reference/nav.md#command-list_visible_structures) | 1/1 | 0/9 | 0 |

## Paired MCP discovery

Compact mode negotiated `2025-06-18` and listed eight tools. The [five unpaired schemas](mcp-inputs.md) and their two recorded approval hints matched after removing descriptions. Three additional tools were advertised. None of the three was called.

| Tool | Required input | Other inputs | Read-only hint | Destructive hint |
| --- | --- | --- | --- | --- |
| `pilot_task` | `goal` | `character`, `max_minutes`, `max_steps`, `scopes` | false | false |
| `pilot_task_status` | — | `since`, `task_id` | true | false |
| `pilot_task_stop` | `task_id` | — | false | false |

A false destructive hint does not grant permission to launch or stop a task. Discovery alone cannot establish whether the program could perform those operations.

A one-second passive `wait_for_event` for `object_added` with no nested call yielded `result.isError` and the code `timeout` in the decoded text block. This tests the timeout response. No event was deliberately generated. Delivery, ordering, reconnect behavior and multi-character routing remain open.
