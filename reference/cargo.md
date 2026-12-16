# cargo

[Directory](README.md) · Build 3856649 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command activate_trade_protocol

`cargo` scope · `value` effect · 30 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Partial result** `ball_id`, `item_id`, `online`, `in_reach`, `feral_data_held`, `feral_data_price`, `wallet`, `lenses_held`, `lens_price`, `eve_tokens`, `trade_protocols_held`

The relay window reports holdings, prices and reach. The action returns a refreshed view. Compare holdings with a prior read.

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`, `no_ship`, `not_your_relay`

**Related names** [`get_relay`](cargo.md#command-get_relay) · [`get_trader`](cargo.md#command-get_trader) · [`put_in_storage`](cargo.md#command-put_in_storage)

## Command buy_from_trader

`wallet` scope · `value` effect · 20 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |
| `quantity` | `int` | Required | `minimum=1` |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Reads for `item_id`** [`get_trader`](cargo.md#command-get_trader)

**Return path** `issued`, `pending`, `type_id`, `bought`

**Possible game errors** `unknown_item`, `not_enough`, `not_bought`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`, `no_ship`, `not_a_trader`, `too_far`

**Related names** [`get_trader`](cargo.md#command-get_trader)

## Command buy_lenses

`wallet` scope · `value` effect · 60 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `quantity` | `int` | Required | `minimum=1`, `maximum=100` |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Partial result** `ball_id`, `item_id`, `online`, `in_reach`, `feral_data_held`, `feral_data_price`, `wallet`, `lenses_held`, `lens_price`, `eve_tokens`, `trade_protocols_held`

The relay window reports holdings, prices and reach. The action returns a refreshed view. Compare holdings with a prior read.

**Possible game errors** `not_bought`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`, `no_ship`, `not_your_relay`

**Related names** [`get_relay`](cargo.md#command-get_relay) · [`take_from_storage`](cargo.md#command-take_from_storage)

## Command get_dock_services

`observe` scope · `read` effect · 10 s budget

No arguments.

**Partial result** `point_id`, `point_type_id`, `services`, `fuel_types`

Fuel choices are resolved to type IDs and names for the current docking point.

**Inside `fuel_types[]`** `type_id`, `type_name`

**Possible game errors** `not_docked`

**Related names** [`dock`](nav.md#command-dock) · [`list_dock_hold`](cargo.md#command-list_dock_hold) · [`refuel_at_dock`](cargo.md#command-refuel_at_dock) · [`take_from_dock`](cargo.md#command-take_from_dock)

## Command get_relay

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Partial result** `ball_id`, `online`, `in_reach`, `item_id`, `feral_data_held`, `feral_data_price`, `wallet`, `lenses_held`, `lens_price`, `eve_tokens`, `trade_protocols_held`

The relay window reports holdings, prices and reach.

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`, `no_ship`, `not_your_relay`

**Related names** [`buy_lenses`](cargo.md#command-buy_lenses) · [`put_in_storage`](cargo.md#command-put_in_storage) · [`sell_feral_data`](cargo.md#command-sell_feral_data)

## Command get_trader

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Return path** `ball_id`, `access_range`, `distance`, `for_sale`, `wanted`, `wealth`

**Inside `for_sale[]`** `item_id`, `type_id`, `quantity`, `price`, `type_name`

**Inside `wanted[]`** `type_id`, `quantity`, `price`, `type_name`, `carried`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`, `no_ship`, `not_a_trader`, `too_far`

## Command jettison

`cargo` scope · `value` effect · 30 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`NO_MESSAGE_BOX`](conditions.md#no_message_box), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | `0` | `minimum=0` |
| `item_ids` | `list[int]` | Omit | `max_items=200`, `unique=true` |

`item_id` — Zero delegates selection to item_ids.

**Reads for `item_id`** [`list_cargo`](cargo.md#command-list_cargo)

**Reads for `item_ids`** [`list_cargo`](cargo.md#command-list_cargo)

**Return path** `issued`, `pending`, `item_id`

**Return path** `issued`, `pending`, `item_ids`

**Possible game errors** `unknown_item`, `not_jettisoned`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`, `no_ship`, `refused`

**Related names** [`loot`](cargo.md#command-loot) · [`stack_all`](cargo.md#command-stack_all)

## Command launch_item

`build` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `target_id` | `int` | `0` | — |

**Reads for `item_id`** [`list_cargo`](cargo.md#command-list_cargo)

**Reads for `target_id`** [`list_cast_targets`](nav.md#command-list_cast_targets)

**Return path** `launched`, `item_id`, `type_id`, `type_name`, `creation_id`, `message`

**Possible game errors** `unknown_item`, `not_launchable`, `needs_target`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_ship`

**Related names** [`deploy`](ship.md#command-deploy) · [`list_cast_targets`](nav.md#command-list_cast_targets) · [`list_nearby`](nav.md#command-list_nearby)

## Command list_cargo

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

No arguments.

**Return path** `items`, `containers`

**Inside `items[]`** `item_id`, `type_id`, `type_name`, `quantity`, `unit`, `volume`, `is_fuel`, `container_id`

**Inside `containers[]`** `capacity`, `container_id`, `dedicated`, `free`, `name`, `used`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_ship`

**Related names** [`loot`](cargo.md#command-loot)

## Command list_container

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Return path** `ball_id`, `items`

**Inside `items[]`** `item_id`, `type_id`, `type_name`, `quantity`, `unit`, `volume`, `is_fuel`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_lootable`, `too_far`, `unknown_object`

**Related names** [`loot`](cargo.md#command-loot) · [`take_from_container`](cargo.md#command-take_from_container)

## Command list_dock_hold

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`DOCK_HOLD`](conditions.md#dock_hold)

No arguments.

**Return path** `items`

**Inside `items[]`** `item_id`, `type_id`, `type_name`, `quantity`, `unit`, `volume`, `is_fuel`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_hold`

**Related names** [`take_from_dock`](cargo.md#command-take_from_dock)

## Command list_storage

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Return path** `ball_id`, `kind`, `items`

**Inside `items[]`** `item_id`, `type_id`, `type_name`, `quantity`, `unit`, `volume`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_a_storage`

## Command loot

`cargo` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`NO_MESSAGE_BOX`](conditions.md#no_message_box), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Partial result** `issued`, `ball_id`, `contents`, `taken`, `cargo_full`, `prompt_id`, `pending`, `message`, `containers`

Check the actual taken rows. A delayed transfer can add pending and message. A capacity problem or prompt can add container choices.

**Inside `contents[]`** `type_id`, `type_name`, `quantity`

**Inside `taken[]`** `type_id`, `type_name`, `quantity`

**Inside `containers[]`** `container_id`, `name`, `capacity`, `used`, `free`, `dedicated`

**Possible game errors** `unknown_object`, `not_lootable`, `too_far`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `cargo_full`, `docked`, `no_ship`

**Related names** [`answer_prompt`](prompts.md#command-answer_prompt) · [`approach`](nav.md#command-approach) · [`list_cargo`](cargo.md#command-list_cargo)

## Command move_to_container

`cargo` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship), [`NO_MESSAGE_BOX`](conditions.md#no_message_box)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `container_id` | `int` | Required | — |
| `quantity` | `float` | `0` | `minimum=0` |

**Reads for `item_id`** [`list_cargo`](cargo.md#command-list_cargo)

**Reads for `container_id`** [`list_cargo`](cargo.md#command-list_cargo)

`quantity` — Zero selects the whole stack.

**Partial result** `moved`, `item_id`, `container_id`, `container`, `quantity`, `from_item_id`, `left`, `pending`, `message`

A split can report the original stack and remaining quantity alongside the moved item. If the move has not settled, the reply can add pending and message. Check cargo again before considering a retry.

**Possible game errors** `unknown_item`, `unknown_container`, `already_there`, `bad_quantity`, `does_not_fit`

**Related names** [`list_cargo`](cargo.md#command-list_cargo)

## Command put_in_storage

`cargo` scope · `act` effect · 25 s budget · **Wallet may be required**

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`NO_MESSAGE_BOX`](conditions.md#no_message_box), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |
| `quantity` | `float` | `0` | `minimum=0` |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Reads for `item_id`** [`list_cargo`](cargo.md#command-list_cargo)

`quantity` — Zero selects the whole stack.

**Return path** `issued`, `pending`, `ball_id`, `type_id`, `quantity`, `stored`

**Possible game errors** `unknown_item`, `refused`, `not_stored`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_a_storage`

**Related names** [`list_game_messages`](messages.md#command-list_game_messages)

## Command refuel_at_dock

`ship` scope · `act` effect · 40 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `type_id` | `int` | `0` | — |
| `amount` | `int` | `0` | `minimum=0` |

`type_id` — Zero selects the first fuel option.

**Reads for `type_id`** [`get_dock_services`](cargo.md#command-get_dock_services)

`amount` — Zero requests a full tank.

**Return path** `issued`, `pending`, `type_id`, `fuel`, `fuel_capacity`

**Possible game errors** `not_docked`, `no_refueling`, `wrong_fuel`, `tank_full`, `not_refuelled`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `dock_revoked`, `not_settled`

**Related names** [`berth`](nav.md#command-berth) · [`dock`](nav.md#command-dock)

## Command repackage_item

`cargo` scope · `value` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `confirm` | `bool` | `false` | — |
| `destroy_upgrades` | `bool` | `false` | — |

**Return path** `repackaged`, `item_id`, `type_name`

**Possible game errors** `unknown_item`, `not_offered`, `damaged`, `confirm_needed`, `destroys_upgrades`

## Command sell_feral_data

`cargo` scope · `value` effect · 25 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `quantity` | `int` | Required | `minimum=1` |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Return path** `issued`, `pending`, `sold`, `feral_data_held`, `wallet`

**Possible game errors** `not_enough`, `not_sold`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`, `no_ship`, `not_your_relay`

**Related names** [`get_relay`](cargo.md#command-get_relay)

## Command sell_to_trader

`cargo` scope · `value` effect · 20 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `type_id` | `int` | Required | — |
| `quantity` | `int` | Required | `minimum=1` |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Reads for `type_id`** [`get_trader`](cargo.md#command-get_trader)

**Return path** `issued`, `pending`, `type_id`, `sold`

**Possible game errors** `not_wanted`, `not_enough`, `not_sold`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`, `no_ship`, `not_a_trader`, `too_far`

**Related names** [`get_trader`](cargo.md#command-get_trader)

## Command split_stack

`cargo` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship), [`NO_MESSAGE_BOX`](conditions.md#no_message_box)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `quantity` | `float` | Required | `minimum=0` |

**Reads for `item_id`** [`list_cargo`](cargo.md#command-list_cargo)

**Return path** `split`, `pending`, `item_id`, `left`, `new_item_id`, `quantity`, `unit`

**Possible game errors** `unknown_item`, `not_split`, `cannot_split`

**Related names** [`put_in_storage`](cargo.md#command-put_in_storage)

## Command stack_all

`cargo` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | `0` | `minimum=0` |

`ball_id` — Zero selects ship cargo.

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Return path** `issued`, `pending`, `stacks_before`, `stacks_after`, `still_split`

**Inside `still_split[]`** `type_id`, `stacks`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_a_storage`

**Related names** [`loot`](cargo.md#command-loot)

## Command take

`cargo` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Return path** `issued`, `pending`, `ball_id`, `type_name`

**Possible game errors** `unknown_object`, `not_takeable`, `too_far`, `too_hot`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`, `no_ship`

**Related names** [`list_cargo`](cargo.md#command-list_cargo) · [`list_prompts`](prompts.md#command-list_prompts) · [`loot`](cargo.md#command-loot) · [`start_mining`](mining.md#command-start_mining)

## Command take_from_container

`cargo` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`NO_MESSAGE_BOX`](conditions.md#no_message_box), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |
| `quantity` | `float` | `0` | `minimum=0` |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Reads for `item_id`** [`list_container`](cargo.md#command-list_container)

`quantity` — Zero takes the entire stack. For kg stacks a positive amount can be fractional. Counted items require whole units.

**Partial result** `issued`, `pending`, `ball_id`, `taken`, `message`

The reply compares cargo before and after transfer. A delayed result can add a message. Use the stack unit when interpreting fractional quantities.

**Inside `taken[]`** `type_id`, `type_name`, `quantity`

**Possible game errors** `unknown_item`, `bad_quantity`, `does_not_fit`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `cargo_full`, `not_lootable`, `too_far`, `unknown_object`

**Related names** [`list_cargo`](cargo.md#command-list_cargo) · [`loot`](cargo.md#command-loot)

## Command take_from_dock

`cargo` scope · `act` effect · 10 s budget

**Declared conditions** [`DOCK_HOLD`](conditions.md#dock_hold)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | `0` | — |

`item_id` — Zero selects everything in the dock hold.

**Reads for `item_id`** [`list_dock_hold`](cargo.md#command-list_dock_hold)

**Return path** `issued`, `pending`

**Possible game errors** `unknown_item`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_hold`

**Related names** [`dock`](nav.md#command-dock)

## Command take_from_storage

`cargo` scope · `act` effect · 25 s budget · **Wallet may be required**

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`NO_MESSAGE_BOX`](conditions.md#no_message_box), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `item_id` | `int` | `0` | — |
| `type_id` | `int` | `0` | — |
| `quantity` | `float` | `0` | `minimum=0` |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

`item_id` — Zero selects by type_id instead.

**Reads for `item_id`** [`list_storage`](cargo.md#command-list_storage)

`quantity` — Zero selects the whole stack.

**Return path** `issued`, `pending`, `ball_id`, `type_id`, `quantity`, `in_cargo`

**Possible game errors** `no_stack`, `unknown_item`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_a_storage`

**Related names** [`list_storage`](cargo.md#command-list_storage)
