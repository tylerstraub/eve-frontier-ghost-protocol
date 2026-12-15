# cargo

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command activate_trade_protocol

`cargo` scope · `value` effect · 30 s budget

**Declared conditions** `SPACE`, `UNDOCKED`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command buy_from_trader

`wallet` scope · `value` effect · 20 s budget

**Declared conditions** `SPACE`, `UNDOCKED`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |
| `quantity` | `int` | Required | `minimum=1` |

## Command buy_lenses

`wallet` scope · `value` effect · 60 s budget

**Declared conditions** `SPACE`, `UNDOCKED`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `quantity` | `int` | Required | `minimum=1`, `maximum=100` |

## Command get_dock_services

`observe` scope · `read` effect · 10 s budget

No arguments.

## Command get_relay

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command get_trader

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command jettison

`cargo` scope · `value` effect · 30 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `NO_MESSAGE_BOX`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | `0` | `minimum=0` |
| `item_ids` | `list[int]` | Omit | `max_items=200`, `unique=true` |

## Command launch_item

`build` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `target_id` | `int` | `0` | — |

## Command list_cargo

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SHIP`

No arguments.

## Command list_container

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command list_dock_hold

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `DOCK_HOLD`

No arguments.

## Command list_storage

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command loot

`cargo` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `NO_MESSAGE_BOX`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command move_to_container

`cargo` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`, `NO_MESSAGE_BOX`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `container_id` | `int` | Required | — |
| `quantity` | `float` | `0` | `minimum=0` |

## Command put_in_storage

`cargo` scope · `act` effect · 25 s budget · **Wallet may be required**

**Declared conditions** `SPACE`, `UNDOCKED`, `NO_MESSAGE_BOX`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |
| `quantity` | `float` | `0` | `minimum=0` |

## Command refuel_at_dock

`ship` scope · `act` effect · 40 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `type_id` | `int` | `0` | — |
| `amount` | `int` | `0` | `minimum=0` |

## Command repackage_item

`cargo` scope · `value` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `confirm` | `bool` | `false` | — |
| `destroy_upgrades` | `bool` | `false` | — |

## Command sell_feral_data

`cargo` scope · `value` effect · 25 s budget

**Declared conditions** `SPACE`, `UNDOCKED`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `quantity` | `int` | Required | `minimum=1` |

## Command sell_to_trader

`cargo` scope · `value` effect · 20 s budget

**Declared conditions** `SPACE`, `UNDOCKED`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `type_id` | `int` | Required | — |
| `quantity` | `int` | Required | `minimum=1` |

## Command split_stack

`cargo` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`, `NO_MESSAGE_BOX`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `quantity` | `float` | Required | `minimum=0` |

## Command stack_all

`cargo` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | `0` | `minimum=0` |

## Command take

`cargo` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command take_from_container

`cargo` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `NO_MESSAGE_BOX`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |
| `quantity` | `int` | `0` | `minimum=0` |

## Command take_from_dock

`cargo` scope · `act` effect · 10 s budget

**Declared conditions** `DOCK_HOLD`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | `0` | — |

## Command take_from_storage

`cargo` scope · `act` effect · 25 s budget · **Wallet may be required**

**Declared conditions** `SPACE`, `UNDOCKED`, `NO_MESSAGE_BOX`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `item_id` | `int` | `0` | — |
| `type_id` | `int` | `0` | — |
| `quantity` | `float` | `0` | `minimum=0` |
