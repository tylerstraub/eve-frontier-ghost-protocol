# industry

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command assign_builder

`industry` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `assigned` | `bool` | `true` | — |

## Command collect_output

`industry` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`, `module_command(collect_output)`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `destination_id` | `int` | `0` | `minimum=0` |

## Command construct_planned_section

`industry` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `entry_id` | `int` | Required | — |
| `module_id` | `int` | Required | — |

## Command deliver_section

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `port` | `list[int]` | Required | `min_items=2`, `max_items=2` |
| `item_connector` | `int` | `-1` | — |
| `rotation` | `int` | `-1` | — |

## Command get_build_plan

`observe` scope · `read` effect · 10 s budget

No arguments.

## Command jettison_industry_items

`industry` scope · `value` effect · 10 s budget

**Declared conditions** `SPACE`, `module_command(jettison_industry_items)`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

## Command jettison_section

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

## Command list_deliver_ports

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

## Command list_industry

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SHIP`

No arguments.

## Command list_recipes

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SHIP`, `INDUSTRY`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `recipe_id` | `int` | `0` | `minimum=0` |
| `only_runnable` | `bool` | `false` | — |

## Command pause_job

`industry` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`, `module_command(pause_job)`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

## Command plan_section

`industry` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `type_id` | `int` | Required | — |
| `connector_id` | `int` | Required | — |
| `item_connector` | `int` | Required | — |
| `section_id` | `int` | `0` | — |
| `entry_id` | `int` | `0` | — |
| `rotation` | `int` | `0` | — |

## Command preview_recipe

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SHIP`, `module_command(preview_recipe)`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `recipe_id` | `int` | Required | — |
| `runs` | `int` | `0` | `minimum=0` |
| `item_ids` | `list[int]` | Omit | `max_items=512`, `unique=true` |

## Command remove_planned_section

`industry` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `entry_id` | `int` | Required | — |

## Command resume_job

`industry` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`, `module_command(resume_job)`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

## Command select_industry_module

`industry` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

## Command start_job

`industry` scope · `value` effect · 10 s budget

**Declared conditions** `SHIP`, `module_command(start_job)`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `recipe_id` | `int` | Required | — |
| `runs` | `int` | `0` | `minimum=0` |
| `item_ids` | `list[int]` | Omit | `max_items=512`, `unique=true` |

## Command stop_job

`industry` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`, `module_command(stop_job)`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `now` | `bool` | `false` | — |

## Event industry_job_ready

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `job_id` | `int` | Required | — |
| `module_id` | `int` | Required | — |
| `runs` | `float` | Required | — |
| `runs_made` | `float` | Required | — |
| `ended_early` | `bool` | Required | — |
