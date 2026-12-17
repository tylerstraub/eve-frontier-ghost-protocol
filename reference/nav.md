# nav

[Directory](README.md) · Build 3862672 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command add_waypoint

`nav` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `system` | `str` | Required | `or_id=true` |

**Return path** `pending`, `stargate_route`, `waypoints`

**Return path** `stargate_route`, `waypoints`

**Inside `waypoints[]`** `solar_system_id`, `name`

**Possible game errors** `refused`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `ambiguous_system`, `unknown_system`

**Related names** [`get_route`](nav.md#command-get_route) · [`list_cast_targets`](nav.md#command-list_cast_targets) · [`set_route`](nav.md#command-set_route)

## Command approach

`nav` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`SYSTEM_LOADED`](conditions.md#system_loaded), [`SHIP_POWERED`](conditions.md#ship_powered), [`CAN_MOVE`](conditions.md#can_move), [`AUTOHELM`](conditions.md#autohelm), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `distance` | `float` | `0.0` | `minimum=0.0` |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

`distance` — Zero requests the game default.

**Return path** `issued`, `pending`, `ball_id`, `gap`, `current_distance`

**Possible game errors** `not_approachable`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`, `no_ship`, `unknown_object`, `unresolved`

**Related names** [`dock`](nav.md#command-dock) · [`get_direction`](nav.md#command-get_direction) · [`get_ship_state`](nav.md#command-get_ship_state) · [`jump`](nav.md#command-jump) · [`set_flight_input`](nav.md#command-set_flight_input) · [`set_throttle`](nav.md#command-set_throttle) · [`warp_to`](nav.md#command-warp_to)

## Command berth

`nav` scope · `act` effect · 20 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

**Untrusted output paths** `/berthed_ship/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Partial result** `issued`, `pending`, `settled`, `ball_id`, `my_berth`, `berthed_ship`

After the offer check, the action reads the current contract and occupied ship. Check settled separately from pending.

**Inside `my_berth`** `host_id`, `ship_id`, `phase`

**Inside `berthed_ship`** `ship_id`, `name`

**Possible game errors** `too_far`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_a_refuge`, `not_offered`

**Related names** [`approach`](nav.md#command-approach) · [`get_berth`](nav.md#command-get_berth)

## Command board_berthed_ship

`nav` scope · `act` effect · 20 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

**Untrusted output paths** `/berthed_ship/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Partial result** `issued`, `pending`, `settled`, `ball_id`, `my_berth`, `berthed_ship`

After the offer check, the action reads the current contract and occupied ship. Check settled separately from pending.

**Inside `my_berth`** `host_id`, `ship_id`, `phase`

**Inside `berthed_ship`** `ship_id`, `name`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_a_refuge`, `not_offered`

**Related names** [`berth`](nav.md#command-berth)

## Command board_ship

`ship` scope · `act` effect · 25 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Return path** `issued`, `pending`, `ship_item_id`, `settled`

**Possible game errors** `unknown_object`, `not_boarded`

**Related names** [`get_ship_state`](nav.md#command-get_ship_state) · [`list_ships`](nav.md#command-list_ships)

## Command cancel_docking

`nav` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`MAGNET_NOT_CAPTURED`](conditions.md#magnet_not_captured)

No arguments.

**Return path** `cancelled`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_ship`

**Related names** [`available_commands`](api.md#command-available_commands) · [`dock`](nav.md#command-dock)

## Command cast_abort

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

No arguments.

**Return path** `aborted`

**Possible game errors** `refused`

## Command cast_commit

`nav` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

No arguments.

**Return path** `committed`, `static_id`, `charge_s`

**Return path** `committed`, `pending`, `charge_s`, `off_deg`

**Return path** `committed`, `charge_s`, `off_deg`

**Related names** [`cast_abort`](nav.md#command-cast_abort) · [`cast_plot`](nav.md#command-cast_plot) · [`get_cast_status`](nav.md#command-get_cast_status) · [`initiate_static_cast`](nav.md#command-initiate_static_cast)

## Command cast_plot

`nav` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `target_id` | `int` | `0` | — |
| `align` | `bool` | `true` | — |
| `distance` | `float` | `0.0` | `minimum=0.0` |
| `x` | `float` | `0.0` | — |
| `y` | `float` | `0.0` | — |
| `z` | `float` | `0.0` | — |

`target_id` — Zero switches to hop mode.

**Reads for `target_id`** [`list_cast_targets`](nav.md#command-list_cast_targets)

`distance` — In hop mode the minimum is 1,000 metres.

`x` — In hop mode an all-zero point uses current heading.

**Reads for `x`** [`get_ship_state`](nav.md#command-get_ship_state)

**Partial result** `plotted`, `target_id`, `aligning`, `plot`, `hop`

The plotted direction and quote are a snapshot. A hop adds its own distance and direction. Inspect current alignment separately.

**Inside `hop`** `distance`, `direction`

**Inside `plot`** `direction`, `turns_ship`, `circle_rad`, `quote`

**Inside `plot.quote`** `limit`, `castable`, `distance`, `draw`, `energy`, `charge_s`, `transit_s`, `landing_spread`, `arrival`, `cooldown_s`, `fuel_units`, `heat_k`, `reaches`, `walled`, `spare_mw`, `fuel_kg`, `fuel_held_kg`, `fuel_short`, `no_generator`, `overcharge`, `overcharge_room`, `charge_need`, `charge_held`, `temperature_k`, `wall_mw`, `heat_limit_k`, `settle_left_s`, `wait_after_s`, `fuel_open_kg`, `fuel_travel_kg`, `fuel_kind`, `payload_kg`, `capacity_kg`, `over_capacity`

**Possible game errors** `refused`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `bad_direction`, `bad_target`, `no_target`, `too_close`

**Related names** [`cast_commit`](nav.md#command-cast_commit) · [`get_cast_status`](nav.md#command-get_cast_status) · [`list_cast_targets`](nav.md#command-list_cast_targets)

## Command clear_route

`nav` scope · `act` effect · 10 s budget

No arguments.

**Return path** `issued`, `pending`

## Command dock

`nav` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`SYSTEM_LOADED`](conditions.md#system_loaded), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `ship_port` | `list[int]` | Omit | `min_items=2`, `max_items=2` |
| `target_port` | `list[int]` | Omit | `min_items=2`, `max_items=2` |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

`ship_port` — Pair with target_port. Each pair holds section ID then connector ID.

**Reads for `ship_port`** [`list_dock_ports`](nav.md#command-list_dock_ports)

**Reads for `target_port`** [`list_dock_ports`](nav.md#command-list_dock_ports)

**Partial result** `issued`, `pending`, `ball_id`, `target_id`, `ship_port`, `target_port`, `gap`

An issued request includes the selected port plan when available. Its gap is a planning measurement. Confirm attachment with get_dock_status.

**Possible game errors** `not_a_port`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `bad_port`, `docked`, `no_ship`, `port_not_ready`, `too_far`, `unknown_object`, `unknown_port`, `unresolved`

**Related names** [`cancel_docking`](nav.md#command-cancel_docking) · [`fly_to`](nav.md#command-fly_to) · [`get_dock_status`](nav.md#command-get_dock_status) · [`jump`](nav.md#command-jump) · [`list_dock_ports`](nav.md#command-list_dock_ports)

## Command eject_berthed_ship

`nav` scope · `act` effect · 20 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

**Untrusted output paths** `/berthed_ship/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Partial result** `issued`, `pending`, `settled`, `ball_id`, `my_berth`, `berthed_ship`

After the offer check, the action reads the current contract and occupied ship. Check settled separately from pending.

**Inside `my_berth`** `host_id`, `ship_id`, `phase`

**Inside `berthed_ship`** `ship_id`, `name`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_a_refuge`, `not_offered`

## Command fly_to

`nav` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`SYSTEM_LOADED`](conditions.md#system_loaded), [`SHIP_POWERED`](conditions.md#ship_powered), [`CAN_MOVE`](conditions.md#can_move), [`NOT_LEAPING`](conditions.md#not_leaping), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | `0` | — |
| `x` | `float` | `0.0` | — |
| `y` | `float` | `0.0` | — |
| `z` | `float` | `0.0` | — |
| `distance` | `float` | `0.0` | `minimum=0.0` |
| `go_around` | `bool` | `false` | — |

`ball_id` — Zero selects a coordinate destination.

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby) · [`list_overview`](nav.md#command-list_overview)

`distance` — Zero requests a 500 metre gap.

**Partial result** `issued`, `gap`, `current_distance`, `ball_id`, `point`, `dock_range`

Object targets return a ball ID and can add a docking range. Coordinate targets use a point. Current distance is sampled at issue.

**Possible game errors** `unknown_object`, `no_target`, `no_ship`, `navigation_unavailable`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`

**Related names** [`approach`](nav.md#command-approach) · [`cast_plot`](nav.md#command-cast_plot) · [`deactivate_module`](combat.md#command-deactivate_module) · [`dock`](nav.md#command-dock) · [`get_flight_input`](nav.md#command-get_flight_input) · [`get_ship_state`](nav.md#command-get_ship_state) · [`jump`](nav.md#command-jump) · [`look_around`](nav.md#command-look_around) · [`set_flight_input`](nav.md#command-set_flight_input) · [`warp_to`](nav.md#command-warp_to)

## Command get_berth

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

**Untrusted output paths** `/berthed_ship/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Partial result** `ball_id`, `access_range`, `my_berth`, `berth_unavailable`, `item_id`, `offers`, `berthed_ship`

The Refuge lookup adds the selected ball ID to the offer snapshot. Both the contract and occupied ship can be null.

**Inside `my_berth`** `host_id`, `ship_id`, `phase`

**Inside `berthed_ship`** `ship_id`, `name`

**Inside `offers`** `berth`, `undock`, `board`, `swap_and_board`, `eject`, `launch`

**Inside `berth_unavailable`** `message`, `reason`, `seconds_left`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_a_refuge`

**Related names** [`berth`](nav.md#command-berth) · [`undock`](nav.md#command-undock)

## Command get_cast_quote

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `target_id` | `int` | `0` | — |
| `lanterns` | `int` | `0` | `minimum=0` |
| `distance` | `float` | `0.0` | `minimum=0.0` |
| `x` | `float` | `0.0` | — |
| `y` | `float` | `0.0` | — |
| `z` | `float` | `0.0` | — |

`target_id` — Zero switches to hop mode.

**Reads for `target_id`** [`list_cast_targets`](nav.md#command-list_cast_targets)

`lanterns` — Zero uses onboard Emitters. A positive count must match the deploy kit.

`distance` — In hop mode the minimum is 1,000 metres.

`x` — In hop mode an all-zero point uses current heading.

**Reads for `x`** [`get_ship_state`](nav.md#command-get_ship_state)

**Partial result** `castable`, `reaches`, `walled`, `wall_mw`, `heat_limit_k`, `arrival`, `limit`, `distance`, `draw`, `energy`, `charge_s`, `transit_s`, `landing_spread`, `cooldown_s`, `fuel_units`, `heat_k`, `spare_mw`, `fuel_kg`, `fuel_held_kg`, `fuel_short`, `no_generator`, `overcharge`, `overcharge_room`, `charge_need`, `charge_held`, `temperature_k`, `settle_left_s`, `wait_after_s`, `fuel_open_kg`, `fuel_travel_kg`, `fuel_kind`, `payload_kg`, `capacity_kg`, `over_capacity`, `target_id`, `what_if_lanterns`, `hop`, `why_not`

The quote maps limits to reaches. Power, fuel and card fields depend on the available rules. A hop adds distance and direction. A refusal explanation can appear in why_not.

**Inside `hop`** `distance`, `direction`

**Possible game errors** `no_casting_vector`, `no_deploy_kit`, `not_the_kit`

**[Delegated refusal](../docs/results.md#refusal-evidence)** `no_deploy_kit` is raised during validation.

**[Delegated refusal](../docs/results.md#refusal-evidence)** `not_the_kit` is raised during validation.

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `bad_direction`, `bad_target`, `no_target`, `too_close`

**Related names** [`cast_abort`](nav.md#command-cast_abort) · [`list_cast_targets`](nav.md#command-list_cast_targets)

## Command get_cast_status

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

No arguments.

**Return path** `plotted`, `charging`, `plot`, `phase`, `static`, `arrival`

**Inside `arrival`** `outcome`, `where`, `solar_system_id`, `short`, `off_m`, `text`

**Inside `plot`** `direction`, `turns_ship`, `circle_rad`, `quote`, `off_rad`, `aligned`

**Inside `plot.quote`** `limit`, `castable`, `distance`, `draw`, `energy`, `charge_s`, `transit_s`, `landing_spread`, `arrival`, `cooldown_s`, `fuel_units`, `heat_k`, `reaches`, `walled`, `spare_mw`, `fuel_kg`, `fuel_held_kg`, `fuel_short`, `no_generator`, `overcharge`, `overcharge_room`, `charge_need`, `charge_held`, `temperature_k`, `wall_mw`, `heat_limit_k`, `settle_left_s`, `wait_after_s`, `fuel_open_kg`, `fuel_travel_kg`, `fuel_kind`, `payload_kg`, `capacity_kg`, `over_capacity`

**Inside `phase`** `name`, `left_s`, `within_system`

**Inside `static`** `static_id`, `destination`, `inside`, `ready`, `waiting`, `refused`, `quote`, `field`

**Inside `static.waiting`** `cistern_share`, `ready_in_s`

**Inside `static.quote`** `limit`, `castable`, `distance`, `draw`, `energy`, `charge_s`, `transit_s`, `landing_spread`, `arrival`, `cooldown_s`, `fuel_units`, `heat_k`, `reaches`, `walled`, `spare_mw`, `fuel_kg`, `fuel_held_kg`, `fuel_short`, `no_generator`, `overcharge`, `overcharge_room`, `charge_need`, `charge_held`, `temperature_k`, `wall_mw`, `heat_limit_k`, `settle_left_s`, `wait_after_s`, `fuel_open_kg`, `fuel_travel_kg`, `fuel_kind`, `payload_kg`, `capacity_kg`, `over_capacity`

**Inside `static.field`** `centre`, `semi_axes_m`, `axes`, `cast_axis`, `hull_radius_m`, `distance`, `to_edge`

**Related names** [`cast_commit`](nav.md#command-cast_commit) · [`fly_to`](nav.md#command-fly_to) · [`get_cast_quote`](nav.md#command-get_cast_quote) · [`get_ship_state`](nav.md#command-get_ship_state) · [`initiate_static_cast`](nav.md#command-initiate_static_cast) · [`jump`](nav.md#command-jump) · [`list_game_messages`](messages.md#command-list_game_messages)

## Command get_collision_shapes

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `reach` | `float` | `5000.0` | `minimum=100.0`, `maximum=20000.0` |
| `max_triangles` | `int` | `8000` | `minimum=100`, `maximum=15000` |
| `ball_id` | `int` | `0` | `minimum=0` |
| `skip_triangles` | `int` | `0` | `minimum=0` |

`ball_id` — Zero requests all objects in reach.

**Reads for `ball_id`** [`list_collision_objects`](nav.md#command-list_collision_objects)

`skip_triangles` — Use next_skip_triangles for the next page of a single object.

**Partial result** `objects`, `triangles`, `truncated`, `next_skip_triangles`, `reach`

The wrapper adds reach and object type names. Use the continuation offset only when provided. Pieces and sent counts depend on geometry.

**Inside `objects[]`** `ball_id`, `type_name`, `spheres`, `boxes`, `faces`, `pieces`, `pieces_sent`

**Possible game errors** `unknown_object`, `no_ship`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`, `too_soon`

**Related names** [`get_flight_input`](nav.md#command-get_flight_input) · [`list_collision_objects`](nav.md#command-list_collision_objects) · [`look_around`](nav.md#command-look_around)

## Command get_direction

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Return path** `ball_id`, `distance`, `centre_distance`, `direction`, `ahead`, `right`, `up`, `angle_off_nose`

**Possible game errors** `no_ship`, `unknown_object`

**Related names** [`approach`](nav.md#command-approach) · [`list_nearby`](nav.md#command-list_nearby)

## Command get_dock_status

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

No arguments.

**Partial result** `docked`, `docking_mode`, `target_id`, `magnet`, `gap`, `tilt_degrees`, `approach`

The dock read combines attachment with approach progress. Geometry can be absent while no port pair is held.

**Inside `approach`** `state`, `gap`, `tilt_degrees`, `ended`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_ship`

**Related names** [`approach`](nav.md#command-approach) · [`dock`](nav.md#command-dock) · [`get_ship_state`](nav.md#command-get_ship_state)

## Command get_flight_input

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

No arguments.

**Partial result** `pitch`, `yaw`, `roll`, `vertical_strafe`, `horizontal_strafe`, `brake`, `throttle`, `assisted_flight`, `suppressed`, `forward`, `up`, `velocity`, `guided`

The client samples current controls and guidance. The previous ending can outlive a flight. A session change can prevent the read entirely.

**Inside `guided`** `flight`, `target`, `last_end`, `blocked_by`, `detours`, `ended_at`

**Inside `guided.blocked_by`** `ball_id`, `type_name`, `distance`, `bearing`, `clearest`, `cause`

**Inside `guided.ended_at`** `position`, `distance`, `dock_pair`, `short_of_gap`

**Inside `guided.blocked_by.bearing`** `ahead`, `right`, `up`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_ship`, `session_changing`, `system_loading`

**Related names** [`approach`](nav.md#command-approach) · [`dock`](nav.md#command-dock) · [`fly_to`](nav.md#command-fly_to) · [`get_direction`](nav.md#command-get_direction) · [`get_ship_state`](nav.md#command-get_ship_state) · [`jump`](nav.md#command-jump) · [`list_landmarks`](nav.md#command-list_landmarks) · [`look_around`](nav.md#command-look_around)

## Command get_jump_drive_range

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `solar_system_id` | `int` | `0` | `minimum=0` |

`solar_system_id` — Zero requests range alone, without testing a destination.

**Reads for `solar_system_id`** [`list_known_systems`](nav.md#command-list_known_systems)

**Return path** `range_ly`, `solar_system_id`, `distance_ly`, `in_range`

**Return path** `range_ly`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `unknown_system`

**Related names** [`jump`](nav.md#command-jump)

## Command get_map_info

`observe` scope · `read` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `system` | `str` | `""` | `or_id=true` |
| `item_id` | `int` | `0` | `minimum=0` |

`item_id` — Zero selects the system itself.

**Partial result** `system_id`, `item_id`, `title`, `type_name`, `description`, `header`, `body`, `celestials`

The information panel provides header and body entries. A system lookup can add celestial rows.

**Inside `header[]`** `caption`, `text`

**Inside `body[]`** `caption`, `text`

**Inside `celestials[]`** `item_id`, `kind`, `name`, `warpable`

**Possible game errors** `unknown_system`, `no_info`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `ambiguous_system`

**Related names** [`warp_to`](nav.md#command-warp_to)

## Command get_merge_preview

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | `0` | `minimum=0` |

`ball_id` — Zero uses the docked counterpart. Disambiguate multiple connections explicitly.

**Partial result** `ball_id`, `mergeable`, `refusal`, `refusal_text`, `exterior_modules`, `section_count`, `module_count`, `shed_section_ids`, `root_changes`, `stats`

The selected docked creation supplies the preview. A refusal can still leave comparative statistics.

**Inside `exterior_modules`** `now`, `after`, `limit`

**Inside `stats.*`** `now`, `after`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_docked`, `not_docked_with`, `several_docked`

## Command get_route

`observe` scope · `read` effect · 10 s budget

No arguments.

**Return path** `autopilot_on`, `waypoints`, `jumps`, `route`

**Inside `waypoints[]`** `solar_system_id`, `name`

**Inside `route[]`** `solar_system_id`, `name`

**Related names** [`clear_route`](nav.md#command-clear_route)

## Command get_ship_state

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/ship_name`

No arguments.

**Partial result** `in_space`, `berthed`, `berth_host_id`, `solar_system_id`, `ship_item_id`, `ball_id`, `type_id`, `type_name`, `ship_name`, `mode`, `mode_name`, `warp_phase`, `position`, `velocity`, `speed`, `max_speed`, `radius`, `speed_fraction`

When the ship object is absent, all 13 motion and identity fields starting with ball_id can be null. Session identifiers and berth state are sampled separately.

**Possible game errors** `no_character`, `navigation_unavailable`

**Related names** [`list_landmarks`](nav.md#command-list_landmarks) · [`undock_berth`](nav.md#command-undock_berth)

## Command get_system_map

`observe` scope · `read` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `solar_system_id` | `int` | `0` | — |

`solar_system_id` — Zero selects the current system.

**Reads for `solar_system_id`** [`list_landmarks`](nav.md#command-list_landmarks)

**Return path** `solar_system_id`, `solar_system_name`, `resource_potential`, `resource_label`, `composition`, `crude_umbra`, `crude_label`, `infestation_index`, `infestation_label`

**Inside `composition[]`** `category`, `fraction`

**Possible game errors** `unknown_system`

## Command initiate_static_cast

`nav` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Return path** `initiated`, `ball_id`, `static_id`, `destination`

**Possible game errors** `unknown_object`, `not_a_static`, `casting`, `too_far`

**Related names** [`cast_abort`](nav.md#command-cast_abort) · [`cast_commit`](nav.md#command-cast_commit) · [`get_cast_status`](nav.md#command-get_cast_status) · [`jump`](nav.md#command-jump)

## Command jump

`nav` scope · `act` effect · 40 s budget · **Wallet may be required**

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`SYSTEM_LOADED`](conditions.md#system_loaded), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Partial result** `issued`, `pending`, `ball_id`, `gate`, `from_solar_system_id`, `prompt_id`, `question`

A newly detected prompt can add its ID and question. A pending reply leaves the destination system unconfirmed.

**Possible game errors** `not_a_gate`, `too_far`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`, `no_ship`, `system_loading`, `unknown_object`, `unresolved`

**Related names** [`answer_prompt`](prompts.md#command-answer_prompt) · [`get_deposit`](build.md#command-get_deposit) · [`get_ship_state`](nav.md#command-get_ship_state) · [`initiate_static_cast`](nav.md#command-initiate_static_cast)

## Command jump_drive

`nav` scope · `act` effect · 40 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`SYSTEM_LOADED`](conditions.md#system_loaded), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `solar_system_id` | `int` | Required | — |

**Reads for `solar_system_id`** [`list_known_systems`](nav.md#command-list_known_systems)

**Return path** `issued`, `pending`, `solar_system_id`, `from_solar_system_id`, `distance_ly`, `range_ly`

**Possible game errors** `no_jump_drive`, `same_system`, `too_far`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`, `no_ship`, `system_loading`, `unknown_system`

**Related names** [`get_jump_drive_range`](nav.md#command-get_jump_drive_range) · [`get_ship_state`](nav.md#command-get_ship_state) · [`jump`](nav.md#command-jump)

## Command jump_gate

`nav` scope · `act` effect · 55 s budget · **Wallet may be required**

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Return path** `issued`, `pending`, `ball_id`, `jumped`, `solar_system_id`

**Possible game errors** `too_far`, `not_jumped`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_a_gate`

**Related names** [`jump`](nav.md#command-jump)

## Command launch_berthed_ship

`nav` scope · `act` effect · 20 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

**Untrusted output paths** `/berthed_ship/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Partial result** `issued`, `pending`, `settled`, `ball_id`, `my_berth`, `berthed_ship`

After the offer check, the action reads the current contract and occupied ship. Check settled separately from pending.

**Inside `my_berth`** `host_id`, `ship_id`, `phase`

**Inside `berthed_ship`** `ship_id`, `name`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_a_refuge`, `not_offered`

**Related names** [`berth`](nav.md#command-berth)

## Command list_beacons

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

No arguments.

**Return path** `beacons`

**Inside `beacons[]`** `beacon_id`, `type_id`, `type_name`, `channel`, `mine`, `distance`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_ship`

## Command list_cast_targets

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `offset` | `int` | `0` | `minimum=0` |

**Return path** `count`, `truncated`, `targets`

**Inside `targets[]`** `target_id`, `kind`, `name`, `distance`

## Command list_collision_objects

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `reach` | `float` | `5000.0` | `minimum=100.0`, `maximum=20000.0` |

**Return path** `reach`, `count`, `objects`

**Inside `objects[]`** `ball_id`, `gap`, `radius`, `spheres`, `boxes`, `pieces`, `triangles`, `type_name`

**Possible game errors** `no_ship`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`, `too_soon`

**Related names** [`get_collision_shapes`](nav.md#command-get_collision_shapes)

## Command list_dock_ports

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Return path** `ball_id`, `lanes`

**Inside `lanes[]`** `kind`, `ship_ports`, `target_ports`

**Inside `lanes[].ship_ports[]`** `port`, `mark`, `facing`, `position`

**Inside `lanes[].target_ports[]`** `port`, `mark`, `facing`, `position`

**Possible game errors** `refused`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`, `no_ship`, `too_far`, `unknown_object`, `unresolved`

**Related names** [`dock`](nav.md#command-dock)

## Command list_known_systems

`observe` scope · `read` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `query` | `str` | `""` | `max_length=64` |
| `max_jumps` | `int` | `0` | `minimum=0` |
| `reachable_only` | `bool` | `false` | — |
| `limit` | `int` | `0` | `minimum=0`, `maximum=25` |

`max_jumps` — Zero removes the jump limit.

`limit` — Zero chooses the default page size, normally 8 or 25 with a jump limit.

**Partial result** `here`, `known_systems`, `total_matching`, `systems`

The ranker counts matches before limiting the list. A multihop path can include intermediate system names.

**Inside `systems[]`** `id`, `name`, `region`, `distance_ly`, `visited`, `stargate_jumps`, `via`

**Inside `here`** `id`, `name`, `region`

**Possible game errors** `not_on_map`

## Command list_landmarks

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SYSTEM_LOADED`](conditions.md#system_loaded)

**Untrusted output paths** `/landmarks/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `kind` | `str` | `""` | — |

**Return path** `solar_system_id`, `solar_system_name`, `count`, `landmarks`

**Inside `landmarks[]`** `ball_id`, `kind`, `name`, `distance`, `position`

**Possible game errors** `disconnected`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `system_loading`

**Related names** [`jump`](nav.md#command-jump)

## Command list_nearby

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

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

**Inside `objects[]`** `ball_id`, `item_id`, `type_id`, `type_name`, `group_id`, `group_name`, `category_id`, `category_name`, `name`, `owner_id`, `owner_name`, `distance`, `emptied`, `static`

**Possible game errors** `disconnected`

**Related names** [`initiate_static_cast`](nav.md#command-initiate_static_cast) · [`list_overview`](nav.md#command-list_overview) · [`list_signatures`](scan.md#command-list_signatures)

## Command list_overview

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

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

`ball_id` — Zero does not restrict the result to one object.

**Return path** `total`, `ships`, `offset`, `truncated`, `objects`

**Inside `objects[]`** `ball_id`, `item_id`, `type_id`, `type_name`, `group_name`, `name`, `distance`, `azimuth`, `elevation`, `lootable`, `static`

**Related names** [`initiate_static_cast`](nav.md#command-initiate_static_cast) · [`list_nearby`](nav.md#command-list_nearby) · [`loot`](cargo.md#command-loot)

## Command list_ships

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SYSTEM_LOADED`](conditions.md#system_loaded)

**Untrusted output paths** `/ships/*/name`, `/ships/*/owner_name`, `/ships/*/pilot_name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `distance` | `float` | `10000000000000.0` | `minimum=1.0` |

**Return path** `count`, `ships`

**Inside `ships[]`** `ball_id`, `type_name`, `name`, `owner_id`, `owner_name`, `pilot_id`, `pilot_name`, `distance`, `speed`, `npc`, `iff`, `targeting_me`, `attacking_me`, `resolved`

**Possible game errors** `disconnected`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `system_loading`

**Related names** [`get_direction`](nav.md#command-get_direction) · [`jump`](nav.md#command-jump) · [`list_targets`](combat.md#command-list_targets)

## Command list_sites

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SYSTEM_LOADED`](conditions.md#system_loaded)

No arguments.

**Return path** `solar_system_id`, `count`, `sites`

**Inside `sites[]`** `site_id`, `kind`, `distance`

**Possible game errors** `disconnected`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `system_loading`

**Related names** [`get_map_info`](nav.md#command-get_map_info) · [`jump`](nav.md#command-jump) · [`warp_to`](nav.md#command-warp_to)

## Command list_visible_structures

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

**Untrusted output paths** `/structures/*/name`

No arguments.

**Return path** `structures`

**Inside `structures[]`** `item_id`, `type_id`, `kind`, `name`, `channel`, `code`, `mine`, `distance`, `type_name`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_ship`

**Related names** [`set_structure_transponder`](build.md#command-set_structure_transponder) · [`set_transponder_mode`](ship.md#command-set_transponder_mode) · [`warp_to_structure`](nav.md#command-warp_to_structure)

## Command look_around

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `directions` | `str` | `"six"` | — |
| `reach` | `float` | `5000.0` | `minimum=100.0`, `maximum=50000.0` |
| `width` | `float` | `0.0` | `minimum=0.0` |
| `ball_id` | `int` | `0` | — |

`width` — Zero requests a line of negligible width.

`ball_id` — Zero omits the extra directional test.

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Return path** `reach`, `width`, `looks`

**Inside `looks[]`** `name`, `ahead`, `right`, `up`, `direction`, `target`, `distance`, `ball_id`, `type_name`, `clear`

**Possible game errors** `unknown_directions`, `no_ship`, `unknown_object`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`

**Related names** [`get_direction`](nav.md#command-get_direction) · [`list_nearby`](nav.md#command-list_nearby)

## Command merge_section

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | `0` | `minimum=0` |

`ball_id` — Zero uses the docked counterpart. Disambiguate multiple connections explicitly.

**Return path** `merged`, `sections`, `modules`, `shed_section_ids`

**Possible game errors** `nothing_to_merge`, `refused`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_docked`, `not_docked_with`, `several_docked`

**Related names** [`dock`](nav.md#command-dock) · [`get_merge_preview`](nav.md#command-get_merge_preview)

## Command remove_waypoint

`nav` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `system` | `str` | Required | `or_id=true` |

**Return path** `waypoints`

**Inside `waypoints[]`** `solar_system_id`, `name`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `ambiguous_system`, `unknown_system`

## Command set_flight_input

`nav` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`SHIP_POWERED`](conditions.md#ship_powered), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `pitch` | `float` | `0.0` | `minimum=-1.0`, `maximum=1.0` |
| `yaw` | `float` | `0.0` | `minimum=-1.0`, `maximum=1.0` |
| `roll` | `float` | `0.0` | `minimum=-1.0`, `maximum=1.0` |
| `vertical_strafe` | `float` | `0.0` | `minimum=-1.0`, `maximum=1.0` |
| `horizontal_strafe` | `float` | `0.0` | `minimum=-1.0`, `maximum=1.0` |
| `brake` | `float` | `0.0` | `minimum=0.0`, `maximum=1.0` |

**Compatibility** Pilot input can release held controls. Throttle, speed wheel or stick input can clear a held brake. Revocation and disabling external programs also trigger cleanup. Yield to the pilot and discard queued input.

**Partial result** `pitch`, `yaw`, `roll`, `vertical_strafe`, `horizontal_strafe`, `brake`, `throttle`, `assisted_flight`, `suppressed`, `forward`, `up`, `velocity`, `guided`

The client samples current controls and guidance. The previous ending can outlive a flight. A session change can prevent the read entirely.

**Inside `guided`** `flight`, `target`, `last_end`, `blocked_by`, `detours`, `ended_at`

**Inside `guided.blocked_by`** `ball_id`, `type_name`, `distance`, `bearing`, `clearest`, `cause`

**Inside `guided.ended_at`** `position`, `distance`, `dock_pair`, `short_of_gap`

**Inside `guided.blocked_by.bearing`** `ahead`, `right`, `up`

**Possible game errors** `assisted_flight`, `suppressed`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`, `no_ship`, `session_changing`, `system_loading`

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

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `system` | `str` | Required | `or_id=true` |

**Return path** `issued`, `solar_system_id`, `jumps`, `route`

**Return path** `issued`, `solar_system_id`, `jumps`, `route`, `ended_flight`

**Inside `route[]`** `solar_system_id`, `name`

**Possible game errors** `no_route`, `autopilot_off`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `ambiguous_system`, `docked`, `no_ship`, `unknown_system`

**Related names** [`add_waypoint`](nav.md#command-add_waypoint) · [`approach`](nav.md#command-approach) · [`clear_route`](nav.md#command-clear_route) · [`fly_to`](nav.md#command-fly_to) · [`list_cast_targets`](nav.md#command-list_cast_targets)

## Command set_throttle

`nav` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`SHIP_POWERED`](conditions.md#ship_powered), [`CAN_MOVE`](conditions.md#can_move), [`NOT_LEAPING`](conditions.md#not_leaping), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `fraction` | `float` | Required | `minimum=-0.25`, `maximum=1.0` |

**Return path** `issued`, `requested_fraction`, `state`

**Inside `state`** `ball_id`, `berth_host_id`, `berthed`, `in_space`, `max_speed`, `mode`, `mode_name`, `position`, `radius`, `ship_item_id`, `ship_name`, `solar_system_id`, `speed`, `speed_fraction`, `type_id`, `type_name`, `velocity`, `warp_phase`

**Possible game errors** `navigation_unavailable`, `commands_suppressed`, `throttle_not_applied`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_character`

## Command stop

`nav` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`NOT_IN_WARP`](conditions.md#not_in_warp)

No arguments.

**Return path** `issued`, `pending`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`, `no_ship`

**Related names** [`approach`](nav.md#command-approach) · [`get_ship_state`](nav.md#command-get_ship_state)

## Command undock

`nav` scope · `act` effect · 10 s budget

**Declared conditions** [`DOCKED_ANYWHERE`](conditions.md#docked_anywhere)

No arguments.

**Return path** `issued`, `pending`, `point_id`

**Possible game errors** `not_docked`

## Command undock_berth

`nav` scope · `act` effect · 20 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

**Untrusted output paths** `/berthed_ship/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | `0` | `minimum=0` |

`ball_id` — Zero selects the current Refuge.

**Partial result** `issued`, `pending`, `settled`, `ball_id`, `my_berth`, `berthed_ship`, `max_speed`

After the offer check, the action reads the current contract and occupied ship. Check settled separately from pending. The undock reply can also include speed.

**Inside `my_berth`** `host_id`, `ship_id`, `phase`

**Inside `berthed_ship`** `ship_id`, `name`

**Possible game errors** `not_berthed`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_a_refuge`, `not_offered`

**Related names** [`berth`](nav.md#command-berth) · [`get_ship_state`](nav.md#command-get_ship_state) · [`undock`](nav.md#command-undock)

## Command warp_to

`nav` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`SYSTEM_LOADED`](conditions.md#system_loaded), [`SHIP_POWERED`](conditions.md#ship_powered), [`NOT_SCRAMBLED`](conditions.md#not_scrambled), [`WARP_ALLOWED`](conditions.md#warp_allowed), [`WARP_ENGINE`](conditions.md#warp_engine), [`HAS_FUEL`](conditions.md#has_fuel), [`NOT_OVERLOADED`](conditions.md#not_overloaded), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `distance` | `float` | `0.0` | `minimum=0.0`, `maximum=100000.0` |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Return path** `issued`, `pending`, `ball_id`, `distance`

**Possible game errors** `warping`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `beyond_target`, `distance_not_offered`, `docked`, `no_ship`, `too_close`, `unknown_object`, `unresolved`

**Related names** [`approach`](nav.md#command-approach) · [`get_ship_state`](nav.md#command-get_ship_state) · [`jump`](nav.md#command-jump)

## Command warp_to_beacon

`nav` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`SYSTEM_LOADED`](conditions.md#system_loaded), [`SHIP_POWERED`](conditions.md#ship_powered), [`NOT_SCRAMBLED`](conditions.md#not_scrambled), [`WARP_ALLOWED`](conditions.md#warp_allowed), [`WARP_ENGINE`](conditions.md#warp_engine), [`HAS_FUEL`](conditions.md#has_fuel), [`NOT_OVERLOADED`](conditions.md#not_overloaded), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `beacon_id` | `int` | Required | — |

**Reads for `beacon_id`** [`list_beacons`](nav.md#command-list_beacons)

**Return path** `issued`, `pending`, `beacon_id`

**Possible game errors** `warping`, `unknown_beacon`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`, `no_ship`

**Related names** [`get_ship_state`](nav.md#command-get_ship_state) · [`jump`](nav.md#command-jump)

## Command warp_to_structure

`nav` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`SYSTEM_LOADED`](conditions.md#system_loaded), [`SHIP_POWERED`](conditions.md#ship_powered), [`NOT_SCRAMBLED`](conditions.md#not_scrambled), [`WARP_ALLOWED`](conditions.md#warp_allowed), [`WARP_ENGINE`](conditions.md#warp_engine), [`HAS_FUEL`](conditions.md#has_fuel), [`NOT_OVERLOADED`](conditions.md#not_overloaded), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | `0` | — |
| `ball_id` | `int` | `0` | — |

`item_id` — Zero selects by ball_id instead.

**Reads for `item_id`** [`list_my_structures`](build.md#command-list_my_structures) · [`list_visible_structures`](nav.md#command-list_visible_structures)

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Return path** `issued`, `pending`, `item_id`

**Possible game errors** `warping`, `no_target`, `unknown_structure`, `other_system`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`, `no_ship`, `not_a_structure`, `too_close`, `unknown_object`, `unresolved`

**Related names** [`approach`](nav.md#command-approach) · [`get_ship_state`](nav.md#command-get_ship_state) · [`jump`](nav.md#command-jump) · [`list_my_structures`](build.md#command-list_my_structures) · [`list_nearby`](nav.md#command-list_nearby) · [`list_visible_structures`](nav.md#command-list_visible_structures) · [`warp_to`](nav.md#command-warp_to)

## Event came_to_rest

`observe` scope · `read` effect

Outside warp, speed dropped below 2 m/s after exceeding 20 m/s. This can also follow an impact.

**Producer** The flight watcher samples ship, location and movement state at 0.25 s intervals.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `speed` | `float` | Required | — |

## Event cast_arrived

`observe` scope · `read` effect

**Untrusted output paths** `/text`

A reported landing includes an outcome and a separate location category. See [cast results](../docs/changes-3856649.md#cast-results) for units and unknowns.

**Producer** The cast watcher uses a local sequence over up to ten reports. See [cast history](../docs/events.md#producer-coverage-and-cast-history).

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `outcome` | `str` | Required | — |
| `where` | `str` | Required | — |
| `solar_system_id` | `int` | Required | — |
| `short` | `float` | Required | — |
| `off_m` | `float` | Required | — |
| `text` | `str` | Required | — |

## Event collision

`observe` scope · `read` effect

Reports a fresh contact. A zero ball_id means the other object was unspecified.

**Producer** The collision watcher advances through a local history of up to 50 contacts by sequence.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `intensity` | `float` | Required | — |
| `ball_id` | `int` | Required | — |

## Event dock_changed

`observe` scope · `read` effect

The docked flag changed. A committed docking plan alone does not establish attachment.

**Producer** The flight watcher samples ship, location and movement state at 0.25 s intervals.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `docked` | `bool` | Required | — |
| `point_id` | `int` | Required | — |

## Event jumped

`observe` scope · `read` effect

A system transition completed. Invalidate old object IDs and take a new local snapshot.

**Producer** The flight watcher samples ship, location and movement state at 0.25 s intervals.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `from_solar_system_id` | `int` | Required | — |
| `to_solar_system_id` | `int` | Required | — |
| `to_solar_system_name` | `str` | Required | — |

## Event object_added

`observe` scope · `read` effect

Reports resolved arrivals after the initial snapshot. Asteroids are excluded. A zero item_id can indicate a withheld identity.

**Producer** The nearby watcher checks the current system and local object set at 0.5 s intervals.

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

**Producer** The nearby watcher checks the current system and local object set at 0.5 s intervals.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `type_id` | `int` | Required | — |
| `type_name` | `str` | Required | — |

## Event speed_reached

`observe` scope · `read` effect

The signed speed fraction stayed within 0.02 of the requested throttle for one second. A replacement target can prevent the event.

**Producer** The watcher samples speed while armed. A throttle change can disarm it before the dwell completes.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `target` | `float` | Required | — |
| `speed` | `float` | Required | — |

## Event warp_finished

`observe` scope · `read` effect

Follows actual warp entry. A cancelled alignment emits neither warp event. A zero target_id can mean there was no named object.

**Producer** The flight watcher samples ship, location and movement state at 0.25 s intervals.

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

**Producer** The flight watcher samples ship, location and movement state at 0.25 s intervals.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `solar_system_id` | `int` | Required | — |
