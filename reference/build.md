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

**Partial result** `issued`, `pending`, `type_id`, `ball_id`, `construction_site`, `materials_needed`

A newly visible construction site can add a materials list. Check the assigned ball ID before associating the site with a later deposit.

**Inside `materials_needed[]`** `type_id`, `type_name`, `required`, `deposited`, `remaining`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`, `no_ship`, `not_buildable`, `too_far`, `unknown_type`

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

**Inside `details`** `reserve_radius`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`, `no_ship`, `not_buildable`, `too_far`, `unknown_type`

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

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `unknown_structure`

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

**Partial result** `issued`, `pending`, `ball_id`, `type_id`, `quantity`, `done`, `now_opens`, `built`, `items`

A refreshed deposit window can include item progress. A window that closes or changes kind can instead report what opened or was built.

**Inside `items[]`** `type_id`, `type_name`, `required`, `deposited`, `remaining`

**Inside `built`** `ball_id`, `item_id`, `type_id`, `type_name`

**Possible game errors** `not_required`, `nothing_left`, `unknown_inventory`, `not_deposited`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_deposit_window`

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

**Partial result** `item_id`, `digest`, `settled`, `name`, `description`, `dapp_url`

The reply echoes the requested metadata. Check settled and read back details before relying on the change.

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `unknown_structure`

**Related names** [`get_structure_details`](build.md#command-get_structure_details)

## Command get_deposit

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_landmarks`](nav.md#command-list_landmarks) · [`list_nearby`](nav.md#command-list_nearby)

**Return path** `ball_id`, `kind`, `item_id`, `type_id`, `type_name`, `name`, `items`, `complete`, `inventories`, `can_cancel`, `can_rename`, `gate`

**Inside `inventories[]`** `inventory_id`, `name`, `holds`

**Inside `items[]`** `type_id`, `type_name`, `required`, `deposited`, `remaining`

**Inside `inventories[].holds[]`** `quantity`, `type_id`, `type_name`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_deposit_window`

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

Gate state includes candidate links and system choices. The available lists depend on ownership and gate type.

**Inside `link_candidates[]`** `item_id`, `solar_system_id`, `name`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_a_gate`

## Command get_node_fuel

`observe` scope · `read` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |

**Reads for `item_id`** [`list_my_structures`](build.md#command-list_my_structures)

**Return path** `item_id`, `type_id`, `type_name`, `quantity`, `holds`, `units_per_hour`, `fuels`

**Inside `fuels[]`** `type_id`, `type_name`, `units_per_hour`, `holds`

**Possible game errors** `not_a_network_node`, `not_on_chain`, `no_reading`, `unknown_structure`

## Command get_structure_details

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/name`, `/description`, `/dapp_url`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |

**Reads for `item_id`** [`list_my_structures`](build.md#command-list_my_structures)

**Partial result** `item_id`, `name`, `description`, `dapp_url`

Combines the requested item ID with the three metadata strings. No reading is a separate failure.

**Possible game errors** `no_reading`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `unknown_structure`

## Command get_turret

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Partial result** `ball_id`, `module_types`, `modules`, `charges`, `ammo`, `ammo_types`, `item_id`, `type_id`, `mine`, `online`

The turret read combines ownership and online state with named inventory stacks and supported types.

**Inside `modules[]`** `item_id`, `type_id`, `quantity`, `type_name`

**Inside `charges[]`** `item_id`, `type_id`, `quantity`, `type_name`

**Inside `ammo[]`** `item_id`, `type_id`, `quantity`, `type_name`

**Inside `module_types[]`** `type_id`, `type_name`

**Inside `ammo_types[]`** `type_id`, `type_name`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_a_turret`

## Command link_gate

`wallet` scope · `act` effect · 30 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `gate_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Reads for `gate_id`** [`get_gate`](build.md#command-get_gate)

**Partial result** `issued`, `pending`, `ball_id`, `item_id`, `type_id`, `mine`, `online`, `slingshot`, `destination_system_id`, `linked_gate_id`, `link_candidates`, `destination_choices`, `can_jump`

The action adds the latest gate state when available. A pending reply can lack all of the refreshed fields.

**Inside `link_candidates[]`** `item_id`, `solar_system_id`, `name`

**Possible game errors** `not_a_candidate`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_a_gate`, `not_done`

**Related names** [`get_gate`](build.md#command-get_gate)

## Command list_build_options

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

No arguments.

**Return path** `options`

**Inside `options[]`** `type_id`, `type_name`, `is_network_node`, `materials`, `affordable`, `buildable`, `note`

**Inside `options[].materials[]`** `type_id`, `type_name`, `quantity`, `carried`

**Possible game errors** `no_ship`

**Related names** [`build_structure`](build.md#command-build_structure)

## Command list_my_structures

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/structures/*/name`

No arguments.

**Return path** `structures`

**Inside `structures[]`** `item_id`, `type_id`, `type_name`, `name`, `state`, `solar_system_id`, `is_network_node`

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

**Partial result** `issued`, `pending`, `ball_id`, `module_types`, `modules`, `charges`, `ammo`, `ammo_types`, `item_id`, `type_id`, `mine`, `online`

The load acknowledgement merges a fresh turret read. Compare charge stacks before assuming the requested quantity arrived.

**Inside `modules[]`** `item_id`, `type_id`, `quantity`, `type_name`

**Inside `charges[]`** `item_id`, `type_id`, `quantity`, `type_name`

**Inside `ammo[]`** `item_id`, `type_id`, `quantity`, `type_name`

**Inside `module_types[]`** `type_id`, `type_name`

**Inside `ammo_types[]`** `type_id`, `type_name`

**Possible game errors** `not_yours`, `unknown_slot`, `unknown_item`, `not_a_turret_module`, `no_module`, `not_its_ammo`, `not_loaded`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_a_turret`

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

**Partial result** `issued`, `pending`, `ball_id`, `item_id`, `type_id`, `mine`, `online`, `slingshot`, `destination_system_id`, `linked_gate_id`, `link_candidates`, `destination_choices`, `can_jump`

The action adds the latest gate state when available. A pending reply can lack all of the refreshed fields.

**Inside `link_candidates[]`** `item_id`, `solar_system_id`, `name`

**Possible game errors** `not_a_slingshot`, `not_a_choice`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_a_gate`, `not_done`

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

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `unknown_structure`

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

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_ship`

**Related names** [`list_visible_structures`](nav.md#command-list_visible_structures)

## Command unlink_gate

`wallet` scope · `act` effect · 30 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Partial result** `issued`, `pending`, `ball_id`, `item_id`, `type_id`, `mine`, `online`, `slingshot`, `destination_system_id`, `linked_gate_id`, `link_candidates`, `destination_choices`, `can_jump`

The action adds the latest gate state when available. A pending reply can lack all of the refreshed fields.

**Inside `link_candidates[]`** `item_id`, `solar_system_id`, `name`

**Possible game errors** `not_linked`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_a_gate`, `not_done`

**Related names** [`set_gate_destination`](build.md#command-set_gate_destination)
