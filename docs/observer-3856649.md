# Live observer check on Stillness 3856649

[Build index](builds.md) · [Static declarations](../data/3856649.json) · [Observer guide](observer.md)

**Observed December 16, 2026.** One Windows client under Proton on Linux x86-64, in space and unberthed. The game executable, companion and API package matched the reviewed build. The companion discovered one character. We reused an existing observe-only grant and checked availability before issuing individual reads. No new pairing, writer claim, pilot task or gameplay action was part of the check.

## Catalog and permissions

The authenticated catalog exposed **295 of 297 commands and all 44 events**. The two absent commands were [create_ghost](../reference/ghosts.md#command-create_ghost) and [list_ghost_starts](../reference/ghosts.md#command-list_ghost_starts). Both belong to the Ghosts group. This observation cannot tell us why the group was hidden.

All visible entries matched the snapshot projection for name, group, scope, effect, argument or payload schema and untrusted output paths. The comparison also checked command budgets and the presence of conditional wallet requirements. It ignored descriptions, ordering of required fields and the wording of wallet conditions. It did not test response types, detached execution or the availability of every command.

With `only_available` set to false, [available_commands](../reference/api.md#command-available_commands) returned 295 rows. Of these, 188 outside observe reported `scope_denied`. The other 107 used observe. Five of those declare an [action](permissions.md) and were excluded. Of the remaining 102 reads, 95 were marked available at the time. Availability can change between a check and a call.

## Reply fields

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

## Paired MCP discovery

Compact mode negotiated `2025-06-18` and listed eight tools. The [five unpaired schemas](mcp-inputs.md) and their two recorded approval hints matched after removing descriptions. Three additional tools were advertised. None of the three was called.

| Tool | Required input | Other inputs | Read-only hint | Destructive hint |
| --- | --- | --- | --- | --- |
| `pilot_task` | `goal` | `character`, `max_minutes`, `max_steps`, `scopes` | false | false |
| `pilot_task_status` | — | `since`, `task_id` | true | false |
| `pilot_task_stop` | `task_id` | — | false | false |

A false destructive hint does not grant permission to launch or stop a task. Discovery alone cannot establish whether the program could perform those operations.

A one-second passive `wait_for_event` for `object_added` with no nested call yielded `result.isError` and the code `timeout` in the decoded text block. This tests the timeout response. No event was deliberately generated. Delivery, ordering, reconnect behavior and multi-character routing remain open.
