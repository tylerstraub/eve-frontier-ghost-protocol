# api

[Directory](README.md) · Build 3862672 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command available_commands

`observe` scope · `read` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `only_available` | `bool` | `false` | — |

**Partial result** `situation`, `commands`, `player_accepted_terms`

The availability scan skips hidden groups. A refusal can add a reason and message. A spend condition can add wallet guidance. The terms acknowledgement is merged separately.

**Inside `commands[]`** `name`, `group`, `scope`, `available`, `reason`, `message`, `wallet_when`, `wallet_fix`

## Command clear_lines

`ui` scope · `act` effect · 10 s budget

No arguments.

**Return path** `removed`

**Related names** [`draw_line`](api.md#command-draw_line)

## Command draw_line

`ui` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `x1` | `float` | Required | — |
| `y1` | `float` | Required | — |
| `z1` | `float` | Required | — |
| `x2` | `float` | Required | — |
| `y2` | `float` | Required | — |
| `z2` | `float` | Required | — |
| `color` | `str` | `"#ffcc00"` | `max_length=9` |
| `width` | `float` | `2.0` | `minimum=0.5`, `maximum=12.0` |
| `seconds` | `float` | `2.0` | `minimum=0.05`, `maximum=30.0` |
| `key` | `str` | `""` | `max_length=64` |

**Return path** `key`, `seconds`

**Possible game errors** `debug_lines_off`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `bad_color`

**Related names** [`get_collision_shapes`](nav.md#command-get_collision_shapes) · [`get_ship_state`](nav.md#command-get_ship_state)

## Command get_render_off

`observe` scope · `read` effect · 10 s budget

No arguments.

**Return path** `render_off`

**Related names** [`set_render_off`](api.md#command-set_render_off)

## Command get_view

`observe` scope · `read` effect · 10 s budget

No arguments.

**Return path** `view`, `tab`

## Command list_keys

`observe` scope · `read` effect · 10 s budget

No arguments.

**Return path** `keys`

**Inside `keys[]`** `name`, `label`, `category`, `key`, `reviewed`

**Related names** [`press_key`](api.md#command-press_key)

## Command open_view

`ui` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `view` | `str` | Required | `choices=["inflight", "system_view", "starmap_new", "character_sheet"]` |
| `tab` | `str` | `""` | `choices=["", "character", "shell", "combat_log", "wallet"]` |

**Partial result** `issued`, `pending`, `view`, `tab`, `undocked`, `undocked_why`

The current view and tab are sampled after issuing the request. A detected undock can add an explanation.

**Possible game errors** `unknown_view`, `unknown_tab`

**Related names** [`press_key`](api.md#command-press_key)

## Command press_key

`ui` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `name` | `str` | Required | — |

**Reads for `name`** [`list_keys`](api.md#command-list_keys)

**Partial result** `issued`, `pending`, `name`, `view`, `tab`, `undocked`, `undocked_why`

The current view and tab are sampled after issuing the request. A detected undock can add an explanation.

**Possible game errors** `unknown_key`, `not_reviewed`

**Related names** [`fleet_broadcast`](fleet.md#command-fleet_broadcast) · [`get_view`](api.md#command-get_view) · [`list_keys`](api.md#command-list_keys) · [`list_modules`](ship.md#command-list_modules) · [`open_view`](api.md#command-open_view)

## Command set_render_off

`ui` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `on` | `bool` | Required | — |

**Return path** `render_off`
