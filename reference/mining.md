# mining

[Directory](README.md) · Build 3862672 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command aim_mining

`industry` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `x` | `float` | Required | — |
| `y` | `float` | Required | — |
| `z` | `float` | Required | — |

**Return path** `module_id`, `point`, `aimed`

**Possible game errors** `not_firing`

## Command get_beam_state

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `failures_since` | `int` | `0` | `minimum=0` |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

`failures_since` — Zero requests recent failures.

**Partial result** `module_id`, `firing`, `hitting`, `hit_ball_id`, `reach`, `range`, `failures`, `last_seq`, `last_damage_at`, `heat`, `stopping`, `released_s_ago`, `coolant`

The read combines current aim with recent failures. Release timing and coolant appear only when available.

**Inside `failures[]`** `seq`, `reason`, `at`, `module_id`, `cause`

**Inside `heat`** `level`, `overheated`, `release_in_s`

**Inside `coolant`** `room_id`, `units`, `capacity`, `percent`, `refills_from`, `standby`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_a_beam`, `unknown_module`

**Related names** [`fire_weapon`](combat.md#command-fire_weapon) · [`get_temperature`](shell.md#command-get_temperature) · [`list_modules`](ship.md#command-list_modules) · [`start_mining`](mining.md#command-start_mining) · [`stop_mining`](mining.md#command-stop_mining) · [`stop_weapon`](combat.md#command-stop_weapon)

## Command get_rock_analysis

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Return path** `ball_id`, `lost`, `analyzed_share`, `analyzed`, `solid`, `dwell_s`, `snr`, `materials`

**Inside `materials[]`** `material`, `type_id`, `type_name`, `voxels`, `share`, `variant`

**Inside `materials[].variant`** `variant_id`, `bands`, `ruled_out`

**Inside `materials[].variant.bands[]`** `property_id`, `name`, `low`, `high`

**Possible game errors** `not_a_rock`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_ship`

**Related names** [`start_mining`](mining.md#command-start_mining)

## Command start_mining

`industry` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`module_command(start_mining)`](conditions.md#module-start_mining), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `ball_id` | `int` | Required | — |
| `x` | `float` | `0.0` | — |
| `y` | `float` | `0.0` | — |
| `z` | `float` | `0.0` | — |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Return path** `issued`, `module_id`, `ball_id`, `point`, `distance`

**Possible game errors** `offline`, `unknown_object`, `not_mineable`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`, `no_ship`, `not_a_beam`, `unknown_module`

**Related names** [`aim_mining`](mining.md#command-aim_mining) · [`get_collision_shapes`](nav.md#command-get_collision_shapes) · [`stop_mining`](mining.md#command-stop_mining)

## Command stop_mining

`industry` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Return path** `issued`, `module_id`, `stopping`, `released_s_ago`

**Return path** `issued`, `module_id`, `stopped`, `stopping`

**Possible game errors** `not_firing`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_a_beam`, `unknown_module`

**Related names** [`get_beam_state`](mining.md#command-get_beam_state) · [`start_mining`](mining.md#command-start_mining)

## Event beam_failed

`observe` scope · `read` effect

A beam attempt failed. Preserve the reason key separately from any display text.

**Producer** The failure watcher tracks the latest local failure sequence.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `reason` | `str` | Required | — |
| `module_id` | `int` | Required | — |
| `cause` | `str` | Required | — |

## Event beam_hit_changed

`observe` scope · `read` effect

Contact with a solid surface began or ended. A false hitting flag alone does not identify the cause.

**Producer** The hit watcher compares beam endpoints by module.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `hitting` | `bool` | Required | — |
| `hit_ball_id` | `int` | Required | — |
| `reach` | `float` | Required | — |
