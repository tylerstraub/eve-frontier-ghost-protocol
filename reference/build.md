# build

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command build_structure

`build` scope · `value` effect · 20 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `type_id` | `int` | Required | — |
| `x` | `float` | `0.0` | — |
| `y` | `float` | `0.0` | — |
| `z` | `float` | `1000.0` | — |
| `yaw` | `float` | `0.0` | — |
| `pitch` | `float` | `0.0` | — |
| `roll` | `float` | `0.0` | — |

## Command cancel_construction

`build` scope · `value` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command check_placement

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `type_id` | `int` | Required | — |
| `x` | `float` | `0.0` | — |
| `y` | `float` | `0.0` | — |
| `z` | `float` | `1000.0` | — |
| `yaw` | `float` | `0.0` | — |
| `pitch` | `float` | `0.0` | — |
| `roll` | `float` | `0.0` | — |

## Command deposit_fuel

`wallet` scope · `value` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `fuel_item_id` | `int` | Required | — |
| `quantity` | `int` | Required | `minimum=1` |

## Command deposit_items

`build` scope · `value` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `type_id` | `int` | Required | — |
| `quantity` | `int` | Required | `minimum=1` |
| `inventory_id` | `int` | `0` | — |

## Command dismantle_structure

`build` scope · `value` effect · 20 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command edit_structure_details

`wallet` scope · `act` effect · 30 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `name` | `str` | Required | `max_length=100` |
| `description` | `str` | Required | `max_length=1000` |
| `dapp_url` | `str` | Required | `max_length=500` |

## Command get_deposit

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command get_gate

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/link_candidates/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command get_node_fuel

`observe` scope · `read` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |

## Command get_structure_details

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/name`, `/description`, `/dapp_url`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |

## Command get_turret

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command link_gate

`wallet` scope · `act` effect · 30 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `gate_id` | `int` | Required | — |

## Command list_build_options

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SHIP`

No arguments.

## Command list_my_structures

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/structures/*/name`

No arguments.

## Command load_turret

`build` scope · `act` effect · 15 s budget

**Declared conditions** `SPACE`, `UNDOCKED`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |
| `slot` | `str` | Required | `choices=["module", "ammo"]` |
| `quantity` | `int` | `0` | `minimum=0` |

## Command publish_location

`build` scope · `act` effect · 20 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command rename_structure

`build` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `name` | `str` | Required | `max_length=100` |

## Command set_gate_destination

`build` scope · `act` effect · 30 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `solar_system_id` | `int` | Required | — |

## Command set_structure_online

`wallet` scope · `act` effect · 25 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `online` | `bool` | `true` | — |

## Command set_structure_transponder

`build` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `channel` | `str` | Required | `choices=["off", "tribe", "code"]` |
| `code` | `str` | `""` | `max_length=32` |

## Command unlink_gate

`wallet` scope · `act` effect · 30 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
