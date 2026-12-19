# combat

[Directory](README.md) · Build 3869583 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command activate_module

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship), [`module_command(activate_module)`](conditions.md#module-activate_module)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Return path** `issued`, `module_id`, `active`

**Return path** `issued`, `pending`, `module_id`

**Conditional fields** `held`, `active`, `note`

**Possible game errors** `offline`, `no_booster`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_activatable`, `unknown_module`

**Reason prefixes** `use_`

**Related names** [`deactivate_module`](combat.md#command-deactivate_module) · [`fly_to`](nav.md#command-fly_to) · [`list_abilities`](ship.md#command-list_abilities) · [`set_throttle`](nav.md#command-set_throttle)

## Command aim_weapon

`combat` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `x` | `float` | Required | — |
| `y` | `float` | Required | — |
| `z` | `float` | Required | — |

**Return path** `module_id`, `aimed`

**Possible game errors** `not_firing`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_direction`

## Command cancel_lock

`combat` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_targets`](combat.md#command-list_targets)

**Return path** `issued`, `pending`, `ball_id`

**Possible game errors** `not_locking`

**Related names** [`unlock_target`](combat.md#command-unlock_target)

## Command deactivate_module

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship), [`module_command(deactivate_module)`](conditions.md#module-deactivate_module)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Return path** `issued`, `pending`, `module_id`

**Possible game errors** `not_active`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_activatable`, `unknown_module`

## Command fire_weapon

`combat` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`NOT_WARPING`](conditions.md#not_warping), [`module_command(fire_weapon)`](conditions.md#module-fire_weapon)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `x` | `float` | Required | — |
| `y` | `float` | Required | — |
| `z` | `float` | Required | — |

**Reads for `module_id`** [`list_abilities`](ship.md#command-list_abilities)

**Return path** `issued`, `pending`, `module_id`, `fire_mode`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_direction`, `not_a_weapon`, `unknown_module`

**Related names** [`aim_weapon`](combat.md#command-aim_weapon) · [`get_direction`](nav.md#command-get_direction) · [`stop_weapon`](combat.md#command-stop_weapon)

## Command get_beam_end

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Return path** `module_id`, `end`

**Inside `end`** `distance`, `ball_id`

**Possible game errors** `unknown_module`

**Related names** [`fire_weapon`](combat.md#command-fire_weapon)

## Command list_kill_reports

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/reports/*/victim_name`, `/reports/*/attackers/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `kind` | `str` | `"kills"` | — |

**Return path** `kind`, `reports`

**Inside `reports[]`** `kill_id`, `kill_time`, `solar_system_id`, `solar_system_name`, `victim_id`, `victim_name`, `victim_ship`, `damage_taken`, `attackers`, `items`

**Inside `reports[].attackers[]`** `character_id`, `name`, `ship`, `weapon`, `damage`, `final_blow`

**Inside `reports[].items[]`** `type_id`, `type_name`, `dropped`, `destroyed`

**Possible game errors** `unknown_kind`

## Command list_targets

`observe` scope · `read` effect · 10 s budget

No arguments.

**Return path** `locked`, `health`, `locking`, `active`, `targeted_by`, `attacking_me`

**Inside `health[]`** `ball_id`, `shield`, `armor`, `hull`

**Related names** [`activate_module`](combat.md#command-activate_module) · [`select_target`](combat.md#command-select_target)

## Command lock_target

`combat` scope · `act` effect · 12 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Return path** `issued`, `ball_id`, `locked`

**Possible game errors** `unknown_object`, `lock_not_started`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_ship`

**Related names** [`list_targets`](combat.md#command-list_targets)

## Command ready_module

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `ready` | `bool` | `true` | — |

**Reads for `module_id`** [`list_abilities`](ship.md#command-list_abilities)

**Return path** `module_id`, `armed`, `changed`

**Possible game errors** `unknown_module`, `not_armable`, `not_in_space_view`

**Related names** [`activate_module`](combat.md#command-activate_module) · [`directional_scan`](scan.md#command-directional_scan) · [`fire_weapon`](combat.md#command-fire_weapon) · [`open_view`](api.md#command-open_view) · [`start_mining`](mining.md#command-start_mining)

## Command select_target

`combat` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`TARGET_LOCKED`](conditions.md#target_locked)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_targets`](combat.md#command-list_targets)

**Return path** `issued`, `pending`, `active`

**Possible game errors** `not_locked`

**Related names** [`activate_module`](combat.md#command-activate_module) · [`list_targets`](combat.md#command-list_targets)

## Command stop_weapon

`combat` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

**Return path** `issued`, `module_id`

**Possible game errors** `not_firing`

**Related names** [`fire_weapon`](combat.md#command-fire_weapon)

## Command unlock_target

`combat` scope · `act` effect · 10 s budget

**Declared conditions** [`TARGET_LOCKED`](conditions.md#target_locked)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Return path** `issued`, `pending`, `ball_id`

**Possible game errors** `not_locked`

## Event attacked_by

`observe` scope · `read` effect

The HUD registered the start of aggression from a ship with a lock. Do not count this as individual damage ticks.

**Producer** The aggression watcher compares aggressor state at 0.25 s intervals.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Event hull_critical

`observe` scope · `read` effect

Fires on a downward crossing to 30% hull or less. Track ship loss separately.

**Producer** The health watcher checks vitals and fitted modules at 0.5 s intervals.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `hull` | `float` | Required | — |
| `hull_max` | `float` | Required | — |

## Event hull_low

`observe` scope · `read` effect

Fires on a downward crossing to 60% hull or less. Recovery above the line allows another crossing.

**Producer** The health watcher checks vitals and fitted modules at 0.5 s intervals.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `hull` | `float` | Required | — |
| `hull_max` | `float` | Required | — |

## Event lock_released

`observe` scope · `read` effect

An incoming lock ended. This says nothing about your own target selection.

**Producer** The aggression watcher compares aggressor state at 0.25 s intervals.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Event locked_by

`observe` scope · `read` effect

Another ship has acquired a lock on your ship. This is an incoming lock.

**Producer** The aggression watcher compares aggressor state at 0.25 s intervals.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Event target_locked

`observe` scope · `read` effect

Your outgoing lock completed. Keep the acquisition request separate from this observation.

**Producer** The target watcher samples the current target set at 0.25 s intervals.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Event target_lost

`observe` scope · `read` effect

An outgoing lock ended. Range, loss of the object and manual release can look alike.

**Producer** The target watcher samples the current target set at 0.25 s intervals.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
