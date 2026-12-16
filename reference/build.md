# build

[Directory](README.md) · Build 3856649 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command build_structure

`build` scope · `value` effect · 20 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `type_id` | `int` | Required | — |
| `x` | `float` | `0.0` | — |
| `y` | `float` | `0.0` | — |
| `z` | `float` | `1000.0` | — |
| `yaw` | `float` | `0.0` | — |
| `pitch` | `float` | `0.0` | — |
| `roll` | `float` | `0.0` | — |

**Reads for `type_id`** [`list_build_options`](build.md#command-list_build_options)

**Partial result** `issued`, `pending`, `type_id`, `ball_id`, `construction_site`

**Related names** [`berth`](nav.md#command-berth) · [`deposit_items`](build.md#command-deposit_items) · [`get_berth`](nav.md#command-get_berth) · [`get_deposit`](build.md#command-get_deposit) · [`list_build_options`](build.md#command-list_build_options) · [`list_nearby`](nav.md#command-list_nearby)

## Command cancel_construction

`build` scope · `value` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Return path** `issued`, `pending`, `ball_id`, `removed`

## Command check_placement

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `type_id` | `int` | Required | — |
| `x` | `float` | `0.0` | — |
| `y` | `float` | `0.0` | — |
| `z` | `float` | `1000.0` | — |
| `yaw` | `float` | `0.0` | — |
| `pitch` | `float` | `0.0` | — |
| `roll` | `float` | `0.0` | — |

**Reads for `type_id`** [`list_build_options`](build.md#command-list_build_options)

**Return path** `ok`, `type_id`

**Return path** `ok`, `type_id`, `reason`, `warning`, `details`

**Related names** [`build_structure`](build.md#command-build_structure) · [`list_build_options`](build.md#command-list_build_options)

## Command deposit_fuel

`wallet` scope · `value` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `fuel_item_id` | `int` | Required | — |
| `quantity` | `int` | Required | `minimum=1` |

**Reads for `item_id`** [`list_my_structures`](build.md#command-list_my_structures)

**Reads for `fuel_item_id`** [`list_cargo`](cargo.md#command-list_cargo)

**Return path** `issued`, `pending`, `item_id`, `quantity`

**Possible game errors** `not_a_network_node`, `unknown_item`, `not_fuel`, `wrong_fuel`, `too_many`, `not_deposited`

**Related names** [`get_node_fuel`](build.md#command-get_node_fuel) · [`list_cargo`](cargo.md#command-list_cargo)

## Command deposit_items

`build` scope · `value` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `type_id` | `int` | Required | — |
| `quantity` | `int` | Required | `minimum=1` |
| `inventory_id` | `int` | `0` | — |

**Reads for `ball_id`** [`list_landmarks`](nav.md#command-list_landmarks) · [`list_nearby`](nav.md#command-list_nearby)

**Reads for `type_id`** [`get_deposit`](build.md#command-get_deposit)

`inventory_id` — Zero selects ship cargo.

**Reads for `inventory_id`** [`get_deposit`](build.md#command-get_deposit)

**Partial result** `issued`, `pending`, `ball_id`, `type_id`, `quantity`

**Possible game errors** `not_required`, `nothing_left`, `unknown_inventory`, `not_deposited`

## Command dismantle_structure

`build` scope · `value` effect · 20 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Return path** `issued`, `pending`, `ball_id`, `removed`

**Related names** [`cancel_construction`](build.md#command-cancel_construction)

## Command edit_structure_details

`wallet` scope · `act` effect · 30 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `name` | `str` | Required | `max_length=100` |
| `description` | `str` | Required | `max_length=1000` |
| `dapp_url` | `str` | Required | `max_length=500` |

**Reads for `item_id`** [`list_my_structures`](build.md#command-list_my_structures)

**Partial result** `item_id`, `digest`, `settled`

**Related names** [`get_structure_details`](build.md#command-get_structure_details)

## Command get_deposit

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_landmarks`](nav.md#command-list_landmarks) · [`list_nearby`](nav.md#command-list_nearby)

**Return path** `ball_id`, `kind`, `item_id`, `type_id`, `type_name`, `name`, `items`, `complete`, `inventories`, `can_cancel`, `can_rename`, `gate`

**Related names** [`jump`](nav.md#command-jump)

## Command get_gate

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

**Untrusted output paths** `/link_candidates/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Partial result** `ball_id`, `item_id`, `type_id`, `mine`, `online`, `slingshot`, `destination_system_id`, `linked_gate_id`, `link_candidates`, `destination_choices`, `can_jump`

## Command get_node_fuel

`observe` scope · `read` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |

**Reads for `item_id`** [`list_my_structures`](build.md#command-list_my_structures)

**Return path** `item_id`, `type_id`, `type_name`, `quantity`, `holds`, `units_per_hour`, `fuels`

**Possible game errors** `not_a_network_node`, `not_on_chain`, `no_reading`, `unknown_structure`

## Command get_structure_details

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/name`, `/description`, `/dapp_url`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |

**Reads for `item_id`** [`list_my_structures`](build.md#command-list_my_structures)

**Partial result** `item_id`, `name`, `description`, `dapp_url`

**Possible game errors** `no_reading`

## Command get_turret

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Partial result** `ball_id`, `module_types`, `modules`, `charges`, `ammo`, `ammo_types`

## Command link_gate

`wallet` scope · `act` effect · 30 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `gate_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Reads for `gate_id`** [`get_gate`](build.md#command-get_gate)

**Partial result** `issued`, `pending`, `ball_id`

**Possible game errors** `not_a_candidate`

**Related names** [`get_gate`](build.md#command-get_gate)

## Command list_build_options

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

No arguments.

**Return path** `options`

**Possible game errors** `no_ship`

**Related names** [`build_structure`](build.md#command-build_structure)

## Command list_my_structures

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/structures/*/name`

No arguments.

**Return path** `structures`

## Command load_turret

`build` scope · `act` effect · 15 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |
| `slot` | `str` | Required | `choices=["module", "ammo"]` |
| `quantity` | `int` | `0` | `minimum=0` |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Reads for `item_id`** [`list_cargo`](cargo.md#command-list_cargo)

`quantity` — Zero selects the whole stack.

**Partial result** `issued`, `pending`

**Possible game errors** `not_yours`, `unknown_slot`, `unknown_item`, `not_a_turret_module`, `no_module`, `not_its_ammo`, `not_loaded`

**Related names** [`list_game_messages`](messages.md#command-list_game_messages)

## Command publish_location

`build` scope · `act` effect · 20 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Return path** `issued`, `pending`, `ball_id`, `published`

**Possible game errors** `not_published`

## Command rename_structure

`build` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `name` | `str` | Required | `max_length=100` |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Return path** `issued`, `pending`, `ball_id`, `name`

**Possible game errors** `empty_name`

## Command set_gate_destination

`build` scope · `act` effect · 30 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `solar_system_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

`solar_system_id` — Zero clears the destination.

**Reads for `solar_system_id`** [`get_gate`](build.md#command-get_gate)

**Partial result** `issued`, `pending`, `ball_id`

**Possible game errors** `not_a_slingshot`, `not_a_choice`

**Related names** [`get_gate`](build.md#command-get_gate)

## Command set_structure_online

`wallet` scope · `act` effect · 25 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `online` | `bool` | `true` | — |

**Reads for `item_id`** [`list_my_structures`](build.md#command-list_my_structures)

**Return path** `issued`, `pending`, `item_id`, `online`

**Possible game errors** `no_fuel`, `not_changed`

**Related names** [`deposit_fuel`](build.md#command-deposit_fuel) · [`list_my_structures`](build.md#command-list_my_structures)

## Command set_structure_transponder

`build` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `channel` | `str` | Required | `choices=["off", "tribe", "code"]` |
| `code` | `str` | `""` | `max_length=32` |

**Reads for `item_id`** [`list_visible_structures`](nav.md#command-list_visible_structures)

**Return path** `issued`, `pending`, `item_id`, `channel`

**Possible game errors** `unknown_channel`, `not_yours`

**Related names** [`list_visible_structures`](nav.md#command-list_visible_structures)

## Command unlink_gate

`wallet` scope · `act` effect · 30 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Partial result** `issued`, `pending`, `ball_id`

**Possible game errors** `not_linked`

**Related names** [`set_gate_destination`](build.md#command-set_gate_destination)
