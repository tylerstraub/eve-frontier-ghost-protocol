# shell

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command activate_shell

`character` scope · `act` effect · 20 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/shells/*/name`, `/active_shell/name`, `/nest/shells/*/name`, `/nest/active_shell/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |

## Command ascend

`character` scope · `act` effect · 30 s budget

**Declared conditions** `SPACE`

No arguments.

## Command awaken_shell

`character` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `NEST_OFFERS_IT`

**Untrusted output paths** `/shells/*/name`, `/active_shell/name`, `/nest/shells/*/name`, `/nest/active_shell/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |

## Command create_crown

`character` scope · `act` effect · 30 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `memory_ids` | `list[int]` | Omit | `max_items=6`, `unique=true` |

## Command crown_shell

`character` scope · `act` effect · 20 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/shells/*/name`, `/active_shell/name`, `/nest/shells/*/name`, `/nest/active_shell/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |
| `crown_id` | `int` | Required | — |

## Command delete_crown

`character` scope · `value` effect · 20 s budget

No arguments.

## Command delete_memory

`character` scope · `value` effect · 20 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `memory_id` | `int` | Required | — |
| `tab` | `str` | `""` | `choices=["", "shell", "character"]` |

## Command delete_raiment

`character` scope · `value` effect · 20 s budget

No arguments.

## Command fit_crown

`character` scope · `act` effect · 20 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |

## Command fit_raiment

`character` scope · `act` effect · 20 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |

## Command get_character_sheet

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/incarnation`

No arguments.

## Command get_shell_status

`observe` scope · `read` effect · 10 s budget

No arguments.

## Command get_temperature

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SHIP`

No arguments.

## Command list_nest

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/shells/*/name`, `/active_shell/name`, `/nest/shells/*/name`, `/nest/active_shell/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

## Command rename_shell

`character` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `NEST_OFFERS_IT`

**Untrusted output paths** `/shells/*/name`, `/active_shell/name`, `/nest/shells/*/name`, `/nest/active_shell/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |
| `name` | `str` | Required | `max_length=100` |

## Command sedate_shell

`character` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `NEST_OFFERS_IT`

**Untrusted output paths** `/shells/*/name`, `/active_shell/name`, `/nest/shells/*/name`, `/nest/active_shell/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |

## Command store_shell_in_nest

`cargo` scope · `act` effect · 20 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/shells/*/name`, `/active_shell/name`, `/nest/shells/*/name`, `/nest/active_shell/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |

## Command take_shell_from_nest

`cargo` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `NEST_OFFERS_IT`

**Untrusted output paths** `/shells/*/name`, `/active_shell/name`, `/nest/shells/*/name`, `/nest/active_shell/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |

## Command uncrown_shell

`character` scope · `value` effect · 20 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/shells/*/name`, `/active_shell/name`, `/nest/shells/*/name`, `/nest/active_shell/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |

## Event shell_injured

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `shell_points` | `int` | Required | — |
| `shell_points_cap` | `int` | Required | — |

## Event status_effect_armed

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `key` | `str` | Required | — |
| `name` | `str` | Required | — |
| `grace` | `float` | Required | — |

## Event status_effect_disarmed

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `key` | `str` | Required | — |
| `name` | `str` | Required | — |
| `grace` | `float` | Required | — |
| `triggered` | `bool` | Required | — |

## Event status_effect_triggered

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `key` | `str` | Required | — |
| `name` | `str` | Required | — |
