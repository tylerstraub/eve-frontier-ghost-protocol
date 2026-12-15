# nav

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command add_waypoint

`nav` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `system` | `str` | Required | `or_id=true` |

## Command approach

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `SYSTEM_LOADED`, `SHIP_POWERED`, `CAN_MOVE`, `AUTOHELM`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `distance` | `float` | `0.0` | `minimum=0.0` |

## Command berth

`nav` scope · `act` effect · 20 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/berthed_ship/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command board_berthed_ship

`nav` scope · `act` effect · 20 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/berthed_ship/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command board_ship

`ship` scope · `act` effect · 25 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command cancel_docking

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `MAGNET_NOT_CAPTURED`

No arguments.

## Command cast_abort

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`

No arguments.

## Command cast_commit

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`

No arguments.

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

## Command clear_route

`nav` scope · `act` effect · 10 s budget

No arguments.

## Command dock

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `SYSTEM_LOADED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `ship_port` | `list[int]` | Omit | `min_items=2`, `max_items=2` |
| `target_port` | `list[int]` | Omit | `min_items=2`, `max_items=2` |

## Command eject_berthed_ship

`nav` scope · `act` effect · 20 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/berthed_ship/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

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

## Command get_berth

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/berthed_ship/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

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

## Command get_cast_status

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

No arguments.

## Command get_collision_shapes

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `reach` | `float` | `5000.0` | `minimum=100.0`, `maximum=20000.0` |
| `max_triangles` | `int` | `8000` | `minimum=100`, `maximum=15000` |
| `ball_id` | `int` | `0` | `minimum=0` |
| `skip_triangles` | `int` | `0` | `minimum=0` |

## Command get_direction

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command get_dock_status

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

No arguments.

## Command get_flight_input

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SHIP`

No arguments.

## Command get_jump_drive_range

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `solar_system_id` | `int` | `0` | `minimum=0` |

## Command get_map_info

`observe` scope · `read` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `system` | `str` | `""` | `or_id=true` |
| `item_id` | `int` | `0` | `minimum=0` |

## Command get_merge_preview

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | `0` | `minimum=0` |

## Command get_route

`observe` scope · `read` effect · 10 s budget

No arguments.

## Command get_ship_state

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/ship_name`

No arguments.

## Command get_system_map

`observe` scope · `read` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `solar_system_id` | `int` | `0` | — |

## Command initiate_static_cast

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command jump

`nav` scope · `act` effect · 40 s budget · **Wallet may be required**

**Declared conditions** `SPACE`, `UNDOCKED`, `SYSTEM_LOADED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command jump_drive

`nav` scope · `act` effect · 40 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `SYSTEM_LOADED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `solar_system_id` | `int` | Required | — |

## Command jump_gate

`nav` scope · `act` effect · 55 s budget · **Wallet may be required**

**Declared conditions** `SPACE`, `UNDOCKED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command launch_berthed_ship

`nav` scope · `act` effect · 20 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/berthed_ship/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command list_beacons

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

No arguments.

## Command list_cast_targets

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `offset` | `int` | `0` | `minimum=0` |

## Command list_collision_objects

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `reach` | `float` | `5000.0` | `minimum=100.0`, `maximum=20000.0` |

## Command list_dock_ports

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command list_known_systems

`observe` scope · `read` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `query` | `str` | `""` | `max_length=64` |
| `max_jumps` | `int` | `0` | `minimum=0` |
| `reachable_only` | `bool` | `false` | — |
| `limit` | `int` | `0` | `minimum=0`, `maximum=25` |

## Command list_landmarks

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SYSTEM_LOADED`

**Untrusted output paths** `/landmarks/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `kind` | `str` | `""` | — |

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

## Command list_ships

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SYSTEM_LOADED`

**Untrusted output paths** `/ships/*/name`, `/ships/*/owner_name`, `/ships/*/pilot_name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `distance` | `float` | `10000000000000.0` | `minimum=1.0` |

## Command list_sites

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SYSTEM_LOADED`

No arguments.

## Command list_visible_structures

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/structures/*/name`

No arguments.

## Command look_around

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `directions` | `str` | `"six"` | — |
| `reach` | `float` | `5000.0` | `minimum=100.0`, `maximum=50000.0` |
| `width` | `float` | `0.0` | `minimum=0.0` |
| `ball_id` | `int` | `0` | — |

## Command merge_section

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | `0` | `minimum=0` |

## Command remove_waypoint

`nav` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `system` | `str` | Required | `or_id=true` |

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

## Command set_flight_mode

`nav` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `assisted` | `bool` | Required | — |

## Command set_route

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `system` | `str` | Required | `or_id=true` |

## Command set_throttle

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `SHIP_POWERED`, `CAN_MOVE`, `NOT_LEAPING`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `fraction` | `float` | Required | `minimum=-0.25`, `maximum=1.0` |

## Command stop

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `NOT_IN_WARP`

No arguments.

## Command undock

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `DOCKED_ANYWHERE`

No arguments.

## Command undock_berth

`nav` scope · `act` effect · 20 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/berthed_ship/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | `0` | `minimum=0` |

## Command warp_to

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `SYSTEM_LOADED`, `SHIP_POWERED`, `NOT_SCRAMBLED`, `WARP_ALLOWED`, `WARP_ENGINE`, `HAS_FUEL`, `NOT_OVERLOADED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `distance` | `float` | `0.0` | `minimum=0.0`, `maximum=100000.0` |

## Command warp_to_beacon

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `SYSTEM_LOADED`, `SHIP_POWERED`, `NOT_SCRAMBLED`, `WARP_ALLOWED`, `WARP_ENGINE`, `HAS_FUEL`, `NOT_OVERLOADED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `beacon_id` | `int` | Required | — |

## Command warp_to_structure

`nav` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `SYSTEM_LOADED`, `SHIP_POWERED`, `NOT_SCRAMBLED`, `WARP_ALLOWED`, `WARP_ENGINE`, `HAS_FUEL`, `NOT_OVERLOADED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | `0` | — |
| `ball_id` | `int` | `0` | — |

## Event came_to_rest

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `speed` | `float` | Required | — |

## Event collision

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `intensity` | `float` | Required | — |
| `ball_id` | `int` | Required | — |

## Event dock_changed

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `docked` | `bool` | Required | — |
| `point_id` | `int` | Required | — |

## Event jumped

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `from_solar_system_id` | `int` | Required | — |
| `to_solar_system_id` | `int` | Required | — |
| `to_solar_system_name` | `str` | Required | — |

## Event object_added

`observe` scope · `read` effect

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

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `type_id` | `int` | Required | — |
| `type_name` | `str` | Required | — |

## Event speed_reached

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `target` | `float` | Required | — |
| `speed` | `float` | Required | — |

## Event warp_finished

`observe` scope · `read` effect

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

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `solar_system_id` | `int` | Required | — |
