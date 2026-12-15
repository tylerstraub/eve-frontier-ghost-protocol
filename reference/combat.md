# combat

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command activate_module

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`, `module_command(activate_module)`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

## Command aim_weapon

`combat` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `x` | `float` | Required | — |
| `y` | `float` | Required | — |
| `z` | `float` | Required | — |

## Command cancel_lock

`combat` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command deactivate_module

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`, `module_command(deactivate_module)`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

## Command fire_weapon

`combat` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `NOT_WARPING`, `module_command(fire_weapon)`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `x` | `float` | Required | — |
| `y` | `float` | Required | — |
| `z` | `float` | Required | — |

## Command get_beam_end

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

## Command list_kill_reports

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/reports/*/victim_name`, `/reports/*/attackers/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `kind` | `str` | `"kills"` | — |

## Command list_targets

`observe` scope · `read` effect · 10 s budget

No arguments.

## Command lock_target

`combat` scope · `act` effect · 12 s budget

**Declared conditions** `SPACE`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command ready_module

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `ready` | `bool` | `true` | — |

## Command select_target

`combat` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `TARGET_LOCKED`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command stop_weapon

`combat` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

## Command unlock_target

`combat` scope · `act` effect · 10 s budget

**Declared conditions** `TARGET_LOCKED`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Event attacked_by

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Event hull_critical

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `hull` | `float` | Required | — |
| `hull_max` | `float` | Required | — |

## Event hull_low

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `hull` | `float` | Required | — |
| `hull_max` | `float` | Required | — |

## Event lock_released

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Event locked_by

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Event target_locked

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Event target_lost

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
