# nav

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command add_waypoint

`nav` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `system` | `str` | Required | `or_id=true` |

**Return path** `pending`, `stargate_route`, `waypoints`

**Return path** `stargate_route`, `waypoints`

**Possible game errors** `refused`

**Related names** [`get_route`](nav.md#command-get_route) · [`list_cast_targets`](nav.md#command-list_cast_targets) · [`set_route`](nav.md#command-set_route)

## Command approach

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `SYSTEM_LOADED`, `SHIP_POWERED`, `CAN_MOVE`, `AUTOHELM`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `distance` | `float` | `0.0` | `minimum=0.0` |

**Return path** `issued`, `pending`, `ball_id`, `gap`, `current_distance`

**Possible game errors** `not_approachable`

**Related names** [`dock`](nav.md#command-dock) · [`get_direction`](nav.md#command-get_direction) · [`get_ship_state`](nav.md#command-get_ship_state) · [`jump`](nav.md#command-jump) · [`set_flight_input`](nav.md#command-set_flight_input) · [`set_throttle`](nav.md#command-set_throttle) · [`warp_to`](nav.md#command-warp_to)

## Command berth

`nav` scope · `act` effect · 20 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/berthed_ship/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Partial result** `issued`, `pending`, `settled`, `ball_id`, `my_berth`, `berthed_ship`

**Possible game errors** `too_far`

**Related names** [`approach`](nav.md#command-approach) · [`get_berth`](nav.md#command-get_berth)

## Command board_berthed_ship

`nav` scope · `act` effect · 20 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/berthed_ship/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Partial result** `issued`, `pending`, `settled`, `ball_id`, `my_berth`, `berthed_ship`

**Related names** [`berth`](nav.md#command-berth)

## Command board_ship

`ship` scope · `act` effect · 25 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Return path** `issued`, `pending`, `ship_item_id`, `settled`

**Possible game errors** `unknown_object`, `not_boarded`

**Related names** [`get_ship_state`](nav.md#command-get_ship_state) · [`list_ships`](nav.md#command-list_ships)

## Command cancel_docking

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `MAGNET_NOT_CAPTURED`

No arguments.

**Return path** `cancelled`

**Related names** [`available_commands`](api.md#command-available_commands) · [`dock`](nav.md#command-dock)

## Command cast_abort

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`

No arguments.

**Return path** `aborted`

**Possible game errors** `refused`

## Command cast_commit

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`

No arguments.

**Return path** `committed`, `static_id`, `charge_s`

**Return path** `committed`, `pending`, `charge_s`, `off_deg`

**Return path** `committed`, `charge_s`, `off_deg`

**Related names** [`cast_abort`](nav.md#command-cast_abort) · [`cast_plot`](nav.md#command-cast_plot) · [`get_cast_status`](nav.md#command-get_cast_status) · [`initiate_static_cast`](nav.md#command-initiate_static_cast)

## Command cast_plot

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `target_id` | `int` | `0` | — |
| `align` | `bool` | `true` | — |
| `distance` | `float` | `0.0` | `minimum=0.0` |
| `x` | `float` | `0.0` | — |
| `y` | `float` | `0.0` | — |
| `z` | `float` | `0.0` | — |

**Partial result** `plotted`, `target_id`, `aligning`, `plot`

**Possible game errors** `refused`

**Related names** [`cast_commit`](nav.md#command-cast_commit) · [`get_cast_status`](nav.md#command-get_cast_status) · [`list_cast_targets`](nav.md#command-list_cast_targets)

## Command clear_route

`nav` scope · `act` effect · 10 s budget

No arguments.

**Return path** `issued`, `pending`

## Command dock

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `SYSTEM_LOADED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `ship_port` | `list[int]` | Omit | `min_items=2`, `max_items=2` |
| `target_port` | `list[int]` | Omit | `min_items=2`, `max_items=2` |

**Partial result** `issued`, `pending`, `ball_id`

**Possible game errors** `not_a_port`

**Related names** [`cancel_docking`](nav.md#command-cancel_docking) · [`fly_to`](nav.md#command-fly_to) · [`get_dock_status`](nav.md#command-get_dock_status) · [`jump`](nav.md#command-jump) · [`list_dock_ports`](nav.md#command-list_dock_ports)

## Command eject_berthed_ship

`nav` scope · `act` effect · 20 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/berthed_ship/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Partial result** `issued`, `pending`, `settled`, `ball_id`, `my_berth`, `berthed_ship`

## Command fly_to

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `SYSTEM_LOADED`, `SHIP_POWERED`, `CAN_MOVE`, `NOT_LEAPING`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | `0` | — |
| `x` | `float` | `0.0` | — |
| `y` | `float` | `0.0` | — |
| `z` | `float` | `0.0` | — |
| `distance` | `float` | `0.0` | `minimum=0.0` |
| `go_around` | `bool` | `false` | — |

**Partial result** `issued`, `gap`, `current_distance`

**Possible game errors** `unknown_object`, `no_target`, `no_ship`, `navigation_unavailable`

**Related names** [`approach`](nav.md#command-approach) · [`cast_plot`](nav.md#command-cast_plot) · [`deactivate_module`](combat.md#command-deactivate_module) · [`dock`](nav.md#command-dock) · [`get_flight_input`](nav.md#command-get_flight_input) · [`get_ship_state`](nav.md#command-get_ship_state) · [`jump`](nav.md#command-jump) · [`look_around`](nav.md#command-look_around) · [`set_flight_input`](nav.md#command-set_flight_input) · [`warp_to`](nav.md#command-warp_to)

## Command get_berth

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/berthed_ship/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Partial result** `ball_id`, `access_range`, `my_berth`, `berth_unavailable`

**Related names** [`berth`](nav.md#command-berth) · [`undock`](nav.md#command-undock)

## Command get_cast_quote

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `target_id` | `int` | `0` | — |
| `lanterns` | `int` | `0` | `minimum=0` |
| `distance` | `float` | `0.0` | `minimum=0.0` |
| `x` | `float` | `0.0` | — |
| `y` | `float` | `0.0` | — |
| `z` | `float` | `0.0` | — |

**Partial result** `castable`, `reaches`, `walled`, `wall_mw`, `heat_limit_k`

**Possible game errors** `no_casting_vector`

**Related names** [`cast_abort`](nav.md#command-cast_abort) · [`list_cast_targets`](nav.md#command-list_cast_targets)

## Command get_cast_status

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

No arguments.

**Return path** `plotted`, `charging`, `plot`, `phase`, `static`

**Related names** [`cast_commit`](nav.md#command-cast_commit) · [`fly_to`](nav.md#command-fly_to) · [`get_cast_quote`](nav.md#command-get_cast_quote) · [`get_ship_state`](nav.md#command-get_ship_state) · [`initiate_static_cast`](nav.md#command-initiate_static_cast) · [`jump`](nav.md#command-jump) · [`list_game_messages`](messages.md#command-list_game_messages)

## Command get_collision_shapes

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `reach` | `float` | `5000.0` | `minimum=100.0`, `maximum=20000.0` |
| `max_triangles` | `int` | `8000` | `minimum=100`, `maximum=15000` |
| `ball_id` | `int` | `0` | `minimum=0` |
| `skip_triangles` | `int` | `0` | `minimum=0` |

**Partial result** `objects`, `triangles`, `truncated`, `next_skip_triangles`, `reach`

**Inside `objects[]`** `ball_id`, `type_name`, `spheres`, `boxes`, `faces`

**Possible game errors** `unknown_object`, `no_ship`

**Related names** [`get_flight_input`](nav.md#command-get_flight_input) · [`list_collision_objects`](nav.md#command-list_collision_objects) · [`look_around`](nav.md#command-look_around)

## Command get_direction

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Return path** `ball_id`, `distance`, `centre_distance`, `direction`, `ahead`, `right`, `up`, `angle_off_nose`

**Possible game errors** `no_ship`, `unknown_object`

**Related names** [`approach`](nav.md#command-approach) · [`list_nearby`](nav.md#command-list_nearby)

## Command get_dock_status

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

No arguments.

**Partial result** `docked`, `docking_mode`, `target_id`, `magnet`, `gap`, `tilt_degrees`, `approach`

**Related names** [`approach`](nav.md#command-approach) · [`dock`](nav.md#command-dock) · [`get_ship_state`](nav.md#command-get_ship_state)

## Command get_flight_input

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SHIP`

No arguments.

**Partial result** `pitch`, `yaw`, `roll`, `vertical_strafe`, `horizontal_strafe`, `brake`, `throttle`, `assisted_flight`, `suppressed`, `forward`, `up`, `velocity`, `guided`

**Inside `guided`** `flight`, `target`, `last_end`, `blocked_by`, `detours`, `ended_at`

**Related names** [`approach`](nav.md#command-approach) · [`dock`](nav.md#command-dock) · [`fly_to`](nav.md#command-fly_to) · [`get_direction`](nav.md#command-get_direction) · [`get_ship_state`](nav.md#command-get_ship_state) · [`jump`](nav.md#command-jump) · [`list_landmarks`](nav.md#command-list_landmarks) · [`look_around`](nav.md#command-look_around)

## Command get_jump_drive_range

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `solar_system_id` | `int` | `0` | `minimum=0` |

**Return path** `range_ly`, `solar_system_id`, `distance_ly`, `in_range`

**Return path** `range_ly`

**Related names** [`jump`](nav.md#command-jump)

## Command get_map_info

`observe` scope · `read` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `system` | `str` | `""` | `or_id=true` |
| `item_id` | `int` | `0` | `minimum=0` |

**Partial result** `system_id`, `item_id`

**Possible game errors** `unknown_system`, `no_info`

**Related names** [`warp_to`](nav.md#command-warp_to)

## Command get_merge_preview

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | `0` | `minimum=0` |

**Partial result** `ball_id`, `mergeable`, `refusal`, `refusal_text`, `exterior_modules`, `section_count`, `module_count`, `shed_section_ids`, `root_changes`, `stats`

## Command get_route

`observe` scope · `read` effect · 10 s budget

No arguments.

**Return path** `autopilot_on`, `waypoints`, `jumps`, `route`

**Related names** [`clear_route`](nav.md#command-clear_route)

## Command get_ship_state

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/ship_name`

No arguments.

**Partial result** `in_space`, `berthed`, `berth_host_id`, `solar_system_id`, `ship_item_id`, `ball_id`, `type_id`, `type_name`, `ship_name`, `mode`, `mode_name`, `warp_phase`, `position`, `velocity`, `speed`, `max_speed`, `radius`, `speed_fraction`

**Possible game errors** `no_character`, `navigation_unavailable`

**Related names** [`list_landmarks`](nav.md#command-list_landmarks) · [`undock_berth`](nav.md#command-undock_berth)

## Command get_system_map

`observe` scope · `read` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `solar_system_id` | `int` | `0` | — |

**Return path** `solar_system_id`, `solar_system_name`, `resource_potential`, `resource_label`, `composition`, `crude_umbra`, `crude_label`, `infestation_index`, `infestation_label`

**Possible game errors** `unknown_system`

## Command initiate_static_cast

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Return path** `initiated`, `ball_id`, `static_id`, `destination`

**Possible game errors** `unknown_object`, `not_a_static`, `casting`, `too_far`

**Related names** [`cast_abort`](nav.md#command-cast_abort) · [`cast_commit`](nav.md#command-cast_commit) · [`get_cast_status`](nav.md#command-get_cast_status) · [`jump`](nav.md#command-jump)

## Command jump

`nav` scope · `act` effect · 40 s budget · **Wallet may be required**

**Declared conditions** `SPACE`, `UNDOCKED`, `SYSTEM_LOADED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Partial result** `issued`, `pending`, `ball_id`, `gate`, `from_solar_system_id`

**Possible game errors** `not_a_gate`, `too_far`

**Related names** [`answer_prompt`](prompts.md#command-answer_prompt) · [`get_deposit`](build.md#command-get_deposit) · [`get_ship_state`](nav.md#command-get_ship_state) · [`initiate_static_cast`](nav.md#command-initiate_static_cast)

## Command jump_drive

`nav` scope · `act` effect · 40 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `SYSTEM_LOADED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `solar_system_id` | `int` | Required | — |

**Return path** `issued`, `pending`, `solar_system_id`, `from_solar_system_id`, `distance_ly`, `range_ly`

**Possible game errors** `no_jump_drive`, `same_system`, `too_far`

**Related names** [`get_jump_drive_range`](nav.md#command-get_jump_drive_range) · [`get_ship_state`](nav.md#command-get_ship_state) · [`jump`](nav.md#command-jump)

## Command jump_gate

`nav` scope · `act` effect · 55 s budget · **Wallet may be required**

**Declared conditions** `SPACE`, `UNDOCKED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Return path** `issued`, `pending`, `ball_id`, `jumped`, `solar_system_id`

**Possible game errors** `too_far`, `not_jumped`

**Related names** [`jump`](nav.md#command-jump)

## Command launch_berthed_ship

`nav` scope · `act` effect · 20 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/berthed_ship/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Partial result** `issued`, `pending`, `settled`, `ball_id`, `my_berth`, `berthed_ship`

**Related names** [`berth`](nav.md#command-berth)

## Command list_beacons

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

No arguments.

**Return path** `beacons`

## Command list_cast_targets

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `offset` | `int` | `0` | `minimum=0` |

**Return path** `count`, `truncated`, `targets`

## Command list_collision_objects

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `reach` | `float` | `5000.0` | `minimum=100.0`, `maximum=20000.0` |

**Return path** `reach`, `count`, `objects`

**Possible game errors** `no_ship`

**Related names** [`get_collision_shapes`](nav.md#command-get_collision_shapes)

## Command list_dock_ports

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Return path** `ball_id`, `lanes`

**Possible game errors** `refused`

**Related names** [`dock`](nav.md#command-dock)

## Command list_known_systems

`observe` scope · `read` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `query` | `str` | `""` | `max_length=64` |
| `max_jumps` | `int` | `0` | `minimum=0` |
| `reachable_only` | `bool` | `false` | — |
| `limit` | `int` | `0` | `minimum=0`, `maximum=25` |

**Partial result** `here`, `known_systems`, `total_matching`, `systems`

**Inside `systems[]`** `id`, `name`, `region`, `distance_ly`, `visited`, `stargate_jumps`

**Inside `here`** `id`, `name`, `region`

**Possible game errors** `not_on_map`

## Command list_landmarks

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SYSTEM_LOADED`

**Untrusted output paths** `/landmarks/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `kind` | `str` | `""` | — |

**Return path** `solar_system_id`, `solar_system_name`, `count`, `landmarks`

**Inside `landmarks[]`** `ball_id`, `kind`, `name`, `distance`, `position`

**Possible game errors** `disconnected`

**Related names** [`jump`](nav.md#command-jump)

## Command list_nearby

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/objects/*/name`, `/objects/*/owner_name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `distance` | `float` | `100000.0` | `minimum=1.0` |
| `category_ids` | `list[int]` | Omit | `max_items=50`, `unique=true` |
| `skip_category_ids` | `list[int]` | Omit | `max_items=50`, `unique=true` |
| `group_ids` | `list[int]` | Omit | `max_items=50`, `unique=true` |
| `skip_group_ids` | `list[int]` | Omit | `max_items=50`, `unique=true` |
| `mine` | `bool` | `false` | — |

**Return path** `distance`, `count`, `truncated`, `objects`

**Inside `objects[]`** `ball_id`, `item_id`, `type_id`, `type_name`, `group_id`, `group_name`, `category_id`, `category_name`, `name`, `owner_id`, `owner_name`, `distance`

**Possible game errors** `disconnected`

**Related names** [`initiate_static_cast`](nav.md#command-initiate_static_cast) · [`list_overview`](nav.md#command-list_overview) · [`list_signatures`](scan.md#command-list_signatures)

## Command list_overview

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/objects/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `query` | `str` | `""` | `max_length=100` |
| `lootable_only` | `bool` | `false` | — |
| `limit` | `int` | `25` | `minimum=1`, `maximum=500` |
| `ball_id` | `int` | `0` | `minimum=0` |
| `offset` | `int` | `0` | `minimum=0` |
| `ships_first` | `bool` | `false` | — |
| `ball_ids` | `list[int]` | Omit | `minimum=1`, `min_items=1`, `max_items=500`, `unique=true` |

**Return path** `total`, `ships`, `offset`, `truncated`, `objects`

**Inside `objects[]`** `ball_id`, `item_id`, `type_id`, `type_name`, `group_name`, `name`, `distance`, `azimuth`, `elevation`, `lootable`

**Related names** [`initiate_static_cast`](nav.md#command-initiate_static_cast) · [`list_nearby`](nav.md#command-list_nearby) · [`loot`](cargo.md#command-loot)

## Command list_ships

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SYSTEM_LOADED`

**Untrusted output paths** `/ships/*/name`, `/ships/*/owner_name`, `/ships/*/pilot_name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `distance` | `float` | `10000000000000.0` | `minimum=1.0` |

**Return path** `count`, `ships`

**Possible game errors** `disconnected`

**Related names** [`get_direction`](nav.md#command-get_direction) · [`jump`](nav.md#command-jump) · [`list_targets`](combat.md#command-list_targets)

## Command list_sites

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SYSTEM_LOADED`

No arguments.

**Return path** `solar_system_id`, `count`, `sites`

**Inside `sites[]`** `site_id`, `kind`, `distance`

**Possible game errors** `disconnected`

**Related names** [`get_map_info`](nav.md#command-get_map_info) · [`jump`](nav.md#command-jump) · [`warp_to`](nav.md#command-warp_to)

## Command list_visible_structures

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/structures/*/name`

No arguments.

**Return path** `structures`

**Related names** [`set_structure_transponder`](build.md#command-set_structure_transponder) · [`set_transponder_mode`](ship.md#command-set_transponder_mode) · [`warp_to_structure`](nav.md#command-warp_to_structure)

## Command look_around

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `directions` | `str` | `"six"` | — |
| `reach` | `float` | `5000.0` | `minimum=100.0`, `maximum=50000.0` |
| `width` | `float` | `0.0` | `minimum=0.0` |
| `ball_id` | `int` | `0` | — |

**Return path** `reach`, `width`, `looks`

**Possible game errors** `unknown_directions`, `no_ship`, `unknown_object`

**Related names** [`get_direction`](nav.md#command-get_direction) · [`list_nearby`](nav.md#command-list_nearby)

## Command merge_section

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | `0` | `minimum=0` |

**Return path** `merged`, `sections`, `modules`, `shed_section_ids`

**Possible game errors** `nothing_to_merge`, `refused`

**Related names** [`dock`](nav.md#command-dock) · [`get_merge_preview`](nav.md#command-get_merge_preview)

## Command remove_waypoint

`nav` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `system` | `str` | Required | `or_id=true` |

**Return path** `waypoints`

## Command set_flight_input

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `SHIP_POWERED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `pitch` | `float` | `0.0` | `minimum=-1.0`, `maximum=1.0` |
| `yaw` | `float` | `0.0` | `minimum=-1.0`, `maximum=1.0` |
| `roll` | `float` | `0.0` | `minimum=-1.0`, `maximum=1.0` |
| `vertical_strafe` | `float` | `0.0` | `minimum=-1.0`, `maximum=1.0` |
| `horizontal_strafe` | `float` | `0.0` | `minimum=-1.0`, `maximum=1.0` |
| `brake` | `float` | `0.0` | `minimum=0.0`, `maximum=1.0` |

**Partial result** `pitch`, `yaw`, `roll`, `vertical_strafe`, `horizontal_strafe`, `brake`, `throttle`, `assisted_flight`, `suppressed`, `forward`, `up`, `velocity`, `guided`

**Possible game errors** `assisted_flight`, `suppressed`

**Related names** [`approach`](nav.md#command-approach) · [`jump`](nav.md#command-jump) · [`set_flight_mode`](nav.md#command-set_flight_mode) · [`set_throttle`](nav.md#command-set_throttle)

## Command set_flight_mode

`nav` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `assisted` | `bool` | Required | — |

**Return path** `changed`, `assisted_flight`

**Related names** [`set_flight_input`](nav.md#command-set_flight_input)

## Command set_route

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `system` | `str` | Required | `or_id=true` |

**Return path** `issued`, `solar_system_id`, `jumps`, `route`

**Return path** `issued`, `solar_system_id`, `jumps`, `route`, `ended_flight`

**Possible game errors** `no_route`, `autopilot_off`

**Related names** [`add_waypoint`](nav.md#command-add_waypoint) · [`approach`](nav.md#command-approach) · [`clear_route`](nav.md#command-clear_route) · [`fly_to`](nav.md#command-fly_to) · [`list_cast_targets`](nav.md#command-list_cast_targets)

## Command set_throttle

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `SHIP_POWERED`, `CAN_MOVE`, `NOT_LEAPING`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `fraction` | `float` | Required | `minimum=-0.25`, `maximum=1.0` |

**Return path** `issued`, `requested_fraction`, `state`

**Possible game errors** `navigation_unavailable`, `commands_suppressed`, `throttle_not_applied`

## Command stop

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `NOT_IN_WARP`

No arguments.

**Return path** `issued`, `pending`

**Related names** [`approach`](nav.md#command-approach) · [`get_ship_state`](nav.md#command-get_ship_state)

## Command undock

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `DOCKED_ANYWHERE`

No arguments.

**Return path** `issued`, `pending`, `point_id`

**Possible game errors** `not_docked`

## Command undock_berth

`nav` scope · `act` effect · 20 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/berthed_ship/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | `0` | `minimum=0` |

**Partial result** `issued`, `pending`, `settled`, `ball_id`, `my_berth`, `berthed_ship`

**Possible game errors** `not_berthed`

**Related names** [`berth`](nav.md#command-berth) · [`get_ship_state`](nav.md#command-get_ship_state) · [`undock`](nav.md#command-undock)

## Command warp_to

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `SYSTEM_LOADED`, `SHIP_POWERED`, `NOT_SCRAMBLED`, `WARP_ALLOWED`, `WARP_ENGINE`, `HAS_FUEL`, `NOT_OVERLOADED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `distance` | `float` | `0.0` | `minimum=0.0`, `maximum=100000.0` |

**Return path** `issued`, `pending`, `ball_id`, `distance`

**Possible game errors** `warping`

**Related names** [`approach`](nav.md#command-approach) · [`get_ship_state`](nav.md#command-get_ship_state) · [`jump`](nav.md#command-jump)

## Command warp_to_beacon

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `SYSTEM_LOADED`, `SHIP_POWERED`, `NOT_SCRAMBLED`, `WARP_ALLOWED`, `WARP_ENGINE`, `HAS_FUEL`, `NOT_OVERLOADED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `beacon_id` | `int` | Required | — |

**Return path** `issued`, `pending`, `beacon_id`

**Possible game errors** `warping`, `unknown_beacon`

**Related names** [`get_ship_state`](nav.md#command-get_ship_state) · [`jump`](nav.md#command-jump)

## Command warp_to_structure

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `SYSTEM_LOADED`, `SHIP_POWERED`, `NOT_SCRAMBLED`, `WARP_ALLOWED`, `WARP_ENGINE`, `HAS_FUEL`, `NOT_OVERLOADED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | `0` | — |
| `ball_id` | `int` | `0` | — |

**Return path** `issued`, `pending`, `item_id`

**Possible game errors** `warping`, `no_target`, `unknown_structure`, `other_system`

**Related names** [`approach`](nav.md#command-approach) · [`get_ship_state`](nav.md#command-get_ship_state) · [`jump`](nav.md#command-jump) · [`list_my_structures`](build.md#command-list_my_structures) · [`list_nearby`](nav.md#command-list_nearby) · [`list_visible_structures`](nav.md#command-list_visible_structures) · [`warp_to`](nav.md#command-warp_to)

## Event came_to_rest

`observe` scope · `read` effect

Outside warp, speed dropped below 2 m/s after exceeding 20 m/s. This can also follow an impact.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `speed` | `float` | Required | — |

## Event collision

`observe` scope · `read` effect

Reports a fresh contact. A zero ball_id means the other object was unspecified.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `intensity` | `float` | Required | — |
| `ball_id` | `int` | Required | — |

## Event dock_changed

`observe` scope · `read` effect

The docked flag changed. A committed docking plan alone does not establish attachment.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `docked` | `bool` | Required | — |
| `point_id` | `int` | Required | — |

## Event jumped

`observe` scope · `read` effect

A system transition completed. Invalidate old object IDs and take a new local snapshot.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `from_solar_system_id` | `int` | Required | — |
| `to_solar_system_id` | `int` | Required | — |
| `to_solar_system_name` | `str` | Required | — |

## Event object_added

`observe` scope · `read` effect

Reports resolved arrivals after the initial snapshot. Asteroids are excluded. A zero item_id can indicate a withheld identity.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |
| `type_id` | `int` | Required | — |
| `type_name` | `str` | Required | — |
| `group_name` | `str` | Required | — |
| `category_name` | `str` | Required | — |
| `owner_id` | `int` | Required | — |
| `distance` | `float` | Required | — |

## Event object_removed

`observe` scope · `read` effect

An object left the tracked set. This does not establish destruction. Leaving a system can clear the set silently.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `type_id` | `int` | Required | — |
| `type_name` | `str` | Required | — |

## Event speed_reached

`observe` scope · `read` effect

The signed speed fraction stayed within 0.02 of the requested throttle for one second. A replacement target can prevent the event.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `target` | `float` | Required | — |
| `speed` | `float` | Required | — |

## Event warp_finished

`observe` scope · `read` effect

Follows actual warp entry. A cancelled alignment emits neither warp event. A zero target_id can mean there was no named object.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `solar_system_id` | `int` | Required | — |
| `solar_system_name` | `str` | Required | — |
| `target_id` | `int` | Required | — |
| `distance` | `float` | Required | — |
| `requested_distance` | `float` | Required | — |
| `lands_at_warp_in` | `bool` | Required | — |

## Event warp_started

`observe` scope · `read` effect

The ship left alignment and entered warp. A request or the start of alignment alone is insufficient.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `solar_system_id` | `int` | Required | — |
