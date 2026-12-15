# industry

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command assign_builder

`industry` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `assigned` | `bool` | `true` | — |

**Partial result** `entries`, `assigned`, `links`, `warnings`, `builders`

**Possible game errors** `not_a_builder`

## Command collect_output

`industry` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`, `module_command(collect_output)`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `destination_id` | `int` | `0` | `minimum=0` |

**Partial result** `collected`, `module_id`, `destination_id`, `destination`, `items`

**Possible game errors** `unknown_destination`, `too_far`

**Related names** [`jettison_industry_items`](industry.md#command-jettison_industry_items) · [`stop_job`](industry.md#command-stop_job)

## Command construct_planned_section

`industry` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `entry_id` | `int` | Required | — |
| `module_id` | `int` | Required | — |

**Partial result** `entries`, `assigned`, `links`, `warnings`, `builders`

**Possible game errors** `unknown_entry`, `not_assigned`

**Related names** [`assign_builder`](industry.md#command-assign_builder) · [`deliver_section`](industry.md#command-deliver_section) · [`start_job`](industry.md#command-start_job)

## Command deliver_section

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `port` | `list[int]` | Required | `min_items=2`, `max_items=2` |
| `item_connector` | `int` | `-1` | — |
| `rotation` | `int` | `-1` | — |

**Return path** `delivered`, `module_id`, `section`, `port`, `pose`

**Possible game errors** `offline`, `unknown_port`, `does_not_fit`

**Related names** [`list_deliver_ports`](industry.md#command-list_deliver_ports)

## Command get_build_plan

`observe` scope · `read` effect · 10 s budget

No arguments.

**Partial result** `entries`, `assigned`, `links`, `warnings`, `builders`

## Command jettison_industry_items

`industry` scope · `value` effect · 10 s budget

**Declared conditions** `SPACE`, `module_command(jettison_industry_items)`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

**Return path** `jettisoned`, `module_id`, `can_id`, `items`

**Possible game errors** `deliver_only`

**Related names** [`deliver_section`](industry.md#command-deliver_section) · [`jettison_section`](industry.md#command-jettison_section) · [`loot`](cargo.md#command-loot)

## Command jettison_section

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

**Return path** `jettisoned`, `module_id`, `section`, `creation_id`, `message`

**Related names** [`list_nearby`](nav.md#command-list_nearby) · [`merge_section`](nav.md#command-merge_section)

## Command list_deliver_ports

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

**Return path** `module_id`, `online`, `section`, `ports`, `ports_it_does_not_fit`

## Command list_industry

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SHIP`

No arguments.

**Return path** `modules`

**Inside `modules[]`** `module_id`, `name`, `online`, `job`

**Related names** [`collect_output`](industry.md#command-collect_output) · [`list_recipes`](industry.md#command-list_recipes) · [`stop_job`](industry.md#command-stop_job)

## Command list_recipes

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SHIP`, `INDUSTRY`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `recipe_id` | `int` | `0` | `minimum=0` |
| `only_runnable` | `bool` | `false` | — |

**Return path** `module_id`, `recipes`

**Possible game errors** `unknown_recipe`

**Related names** [`preview_recipe`](industry.md#command-preview_recipe) · [`start_job`](industry.md#command-start_job)

## Command pause_job

`industry` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`, `module_command(pause_job)`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

**Return path** `issued`, `module_id`, `job`

**Possible game errors** `no_job`

**Related names** [`resume_job`](industry.md#command-resume_job)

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

**Partial result** `entries`, `assigned`, `links`, `warnings`, `builders`, `new_entry_id`

**Possible game errors** `bad_anchor`

**Related names** [`construct_planned_section`](industry.md#command-construct_planned_section)

## Command preview_recipe

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SHIP`, `module_command(preview_recipe)`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `recipe_id` | `int` | Required | — |
| `runs` | `int` | `0` | `minimum=0` |
| `item_ids` | `list[int]` | Omit | `max_items=512`, `unique=true` |

**Partial result** `module_id`, `recipe_id`, `recipe`, `kind`, `runs`, `max_runs`, `seconds`, `inputs`, `outputs`, `skipped_outputs`

**Related names** [`show_info`](ship.md#command-show_info) · [`start_job`](industry.md#command-start_job)

## Command remove_planned_section

`industry` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `entry_id` | `int` | Required | — |

**Partial result** `entries`, `assigned`, `links`, `warnings`, `builders`

**Possible game errors** `unknown_entry`

## Command resume_job

`industry` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`, `module_command(resume_job)`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

**Return path** `issued`, `module_id`, `job`

**Possible game errors** `not_paused`, `module_offline`

**Related names** [`set_module_online`](ship.md#command-set_module_online)

## Command select_industry_module

`industry` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

**Return path** `issued`, `pending`, `module_id`

**Possible game errors** `not_selected`

## Command start_job

`industry` scope · `value` effect · 10 s budget

**Declared conditions** `SHIP`, `module_command(start_job)`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `recipe_id` | `int` | Required | — |
| `runs` | `int` | `0` | `minimum=0` |
| `item_ids` | `list[int]` | Omit | `max_items=512`, `unique=true` |

**Partial result** `started`, `module_id`, `job_id`

**Possible game errors** `busy`, `not_started`

**Related names** [`collect_output`](industry.md#command-collect_output) · [`preview_recipe`](industry.md#command-preview_recipe)

## Command stop_job

`industry` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`, `module_command(stop_job)`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `now` | `bool` | `false` | — |

**Return path** `issued`, `module_id`, `job`

**Possible game errors** `no_job`, `already_stopping`

**Related names** [`collect_output`](industry.md#command-collect_output)

## Event industry_job_ready

`observe` scope · `read` effect

Completion notices can repeat upstream. The watcher deduplicates job IDs. A stopped job can become ready when its final run ends.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `job_id` | `int` | Required | — |
| `module_id` | `int` | Required | — |
| `runs` | `float` | Required | — |
| `runs_made` | `float` | Required | — |
| `ended_early` | `bool` | Required | — |
