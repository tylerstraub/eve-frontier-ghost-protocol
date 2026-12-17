# objectives

[Directory](README.md) · Build 3862672 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command get_guidance

`observe` scope · `read` effect · 10 s budget

No arguments.

**Return path** `marks`

**Inside `marks[]`** `kind`, `key`, `name`

**Related names** [`collect_output`](industry.md#command-collect_output) · [`list_objectives`](objectives.md#command-list_objectives) · [`list_recipes`](industry.md#command-list_recipes) · [`select_industry_module`](industry.md#command-select_industry_module) · [`start_job`](industry.md#command-start_job) · [`undock`](nav.md#command-undock)

## Command list_markers

`observe` scope · `read` effect · 10 s budget

No arguments.

**Return path** `markers`

**Inside `markers[]`** `ball_id`, `item_id`, `type_id`, `distance`, `out_of_range`, `type_name`, `position`

**Related names** [`approach`](nav.md#command-approach) · [`fly_to`](nav.md#command-fly_to) · [`get_ship_state`](nav.md#command-get_ship_state) · [`list_nearby`](nav.md#command-list_nearby) · [`list_objectives`](objectives.md#command-list_objectives) · [`lock_target`](combat.md#command-lock_target)

## Command list_objectives

`observe` scope · `read` effect · 10 s budget

No arguments.

**Return path** `objectives`, `completed`, `total`

**Inside `objectives[]`** `key`, `title`, `description`, `completed`, `tasks`

**Inside `objectives[].tasks[]`** `title`, `completed`, `value`, `kind`, `keys`, `marker`, `active`, `progress`

**Related names** [`list_keys`](api.md#command-list_keys) · [`open_view`](api.md#command-open_view) · [`press_key`](api.md#command-press_key)

## Command restart_tutorial

`observe` scope · `act` effect · 10 s budget

No arguments.

**Return path** `active`, `completed`, `total`

**Related names** [`list_objectives`](objectives.md#command-list_objectives)

## Command skip_objective

`observe` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `key` | `str` | Required | — |

**Reads for `key`** [`list_objectives`](objectives.md#command-list_objectives)

**Return path** `skipped`, `completed`, `total`

**Possible game errors** `no_objective`, `not_skipped`

**Related names** [`list_objectives`](objectives.md#command-list_objectives)

## Command skip_tutorial

`observe` scope · `act` effect · 10 s budget

No arguments.

**Return path** `active`

**Possible game errors** `no_tutorial`, `not_skipped`

**Related names** [`restart_tutorial`](objectives.md#command-restart_tutorial)
