# shell

[Directory](README.md) · Build 3869583 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command activate_shell

`character` scope · `act` effect · 20 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

**Untrusted output paths** `/shells/*/name`, `/active_shell/name`, `/nest/shells/*/name`, `/nest/active_shell/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Reads for `item_id`** [`list_nest`](shell.md#command-list_nest)

**Partial result** `issued`, `pending`, `settled`, `nest`

The action places the refreshed snapshot under nest. Check settled separately from pending.

**Inside `nest`** `shells`, `active_shell`, `crowned_count`, `crowned_limit`, `module_id`

**Inside `nest.shells[]`** `item_id`, `type_id`, `name`, `crowned`, `yours`

**Inside `nest.active_shell`** `item_id`, `type_id`, `name`, `crowned`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_your_nest`

## Command ascend

`character` scope · `act` effect · 30 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

No arguments.

**Partial result** `issued`, `pending`, `settled`, `incarnation`, `crown`, `raiment`, `memories`, `character_memories`, `crown_cooldown_seconds`

The progression check summarizes a fresh character sheet. Memory fields here are counts. Read the character sheet for individual records.

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_game`

**Related names** [`get_character_sheet`](shell.md#command-get_character_sheet)

## Command awaken_shell

`character` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`NEST_OFFERS_IT`](conditions.md#nest_offers_it)

**Untrusted output paths** `/shells/*/name`, `/active_shell/name`, `/nest/shells/*/name`, `/nest/active_shell/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Reads for `item_id`** [`list_nest`](shell.md#command-list_nest)

**Compatibility** The Cycle 8 implementation routes to a refusal with NotOffered. Do not assume a successful result.

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_your_nest`, `refused`

**Related names** [`store_shell_in_nest`](shell.md#command-store_shell_in_nest)

## Command create_crown

`character` scope · `act` effect · 30 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `memory_ids` | `list[int]` | Omit | `max_items=6`, `unique=true` |

**Partial result** `crown_item_id`, `woven`, `issued`, `pending`, `settled`, `incarnation`, `crown`, `raiment`, `memories`, `character_memories`, `crown_cooldown_seconds`

The progression summary adds the newly detected cargo item ID, possibly null, and selected memories matched against the earlier bank.

**Inside `woven[]`** `memory_id`, `title`, `depth`

**Inside `woven[].depth[]`** `depth`, `skill`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_game`

**Related names** [`get_character_sheet`](shell.md#command-get_character_sheet)

## Command crown_shell

`character` scope · `act` effect · 20 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

**Untrusted output paths** `/shells/*/name`, `/active_shell/name`, `/nest/shells/*/name`, `/nest/active_shell/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |
| `crown_id` | `int` | Required | — |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Reads for `item_id`** [`list_nest`](shell.md#command-list_nest)

**Reads for `crown_id`** [`list_cargo`](cargo.md#command-list_cargo)

**Partial result** `issued`, `pending`, `settled`, `nest`

The action places the refreshed snapshot under nest. Check settled separately from pending.

**Inside `nest`** `shells`, `active_shell`, `crowned_count`, `crowned_limit`, `module_id`

**Inside `nest.shells[]`** `item_id`, `type_id`, `name`, `crowned`, `yours`

**Inside `nest.active_shell`** `item_id`, `type_id`, `name`, `crowned`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_your_nest`

## Command delete_crown

`character` scope · `value` effect · 20 s budget

No arguments.

**Compatibility** The Cycle 8 help describes this action as unavailable. The shared helper fields below do not imply success.

**Partial result** `issued`, `pending`, `settled`, `incarnation`, `crown`, `raiment`, `memories`, `character_memories`, `crown_cooldown_seconds`

The progression check summarizes a fresh character sheet. Memory fields here are counts. Read the character sheet for individual records.

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_game`

## Command delete_memory

`character` scope · `value` effect · 20 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `memory_id` | `int` | Required | — |
| `tab` | `str` | `""` | `choices=["", "shell", "character"]` |

**Reads for `memory_id`** [`get_character_sheet`](shell.md#command-get_character_sheet)

**Partial result** `issued`, `pending`, `settled`, `incarnation`, `crown`, `raiment`, `memories`, `character_memories`, `crown_cooldown_seconds`

The progression check summarizes a fresh character sheet. Memory fields here are counts. Read the character sheet for individual records.

**Possible game errors** `bad_tab`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_game`

**Related names** [`get_character_sheet`](shell.md#command-get_character_sheet)

## Command delete_raiment

`character` scope · `value` effect · 20 s budget

No arguments.

**Partial result** `issued`, `pending`, `settled`, `incarnation`, `crown`, `raiment`, `memories`, `character_memories`, `crown_cooldown_seconds`

The progression check summarizes a fresh character sheet. Memory fields here are counts. Read the character sheet for individual records.

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_game`

## Command fit_crown

`character` scope · `act` effect · 20 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |

**Reads for `item_id`** [`list_cargo`](cargo.md#command-list_cargo)

**Partial result** `issued`, `pending`, `settled`, `incarnation`, `crown`, `raiment`, `memories`, `character_memories`, `crown_cooldown_seconds`

The progression check summarizes a fresh character sheet. Memory fields here are counts. Read the character sheet for individual records.

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_game`

**Related names** [`get_character_sheet`](shell.md#command-get_character_sheet)

## Command fit_raiment

`character` scope · `act` effect · 20 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |

**Reads for `item_id`** [`list_cargo`](cargo.md#command-list_cargo)

**Partial result** `issued`, `pending`, `settled`, `incarnation`, `crown`, `raiment`, `memories`, `character_memories`, `crown_cooldown_seconds`

The progression check summarizes a fresh character sheet. Memory fields here are counts. Read the character sheet for individual records.

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_game`

## Command get_character_sheet

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/incarnation`

No arguments.

**Partial result** `character_id`, `character_name`, `wallet_address`, `incarnation`, `crown`, `raiment`, `skills`, `memories`, `memories_unavailable`, `character_memories`, `crown_cooldown_seconds`, `ascend_offered`, `near_own_hangar`

The sheet adds identity to skills and progression data. Check memories_unavailable before treating an empty memory list as authoritative. The progression commands summarize these memory lists as counts.

**Inside `skills[]`** `name`, `complexity`, `inherited`, `acquired`, `effects`

**Inside `skills[].effects[]`** `name`, `bonus`

**Inside `memories[]`** `memory_id`, `title`, `description`, `depth`, `date`, `on_crown`

**Inside `character_memories[]`** `memory_id`, `title`, `description`, `depth`, `date`, `on_crown`

**Inside `memories[].depth[]`** `skill`, `depth`

**Inside `character_memories[].depth[]`** `skill`, `depth`

**Possible game errors** `not_in_game`

**Related names** [`get_shell_status`](shell.md#command-get_shell_status)

## Command get_shell_status

`observe` scope · `read` effect · 10 s budget

No arguments.

**Return path** `condition`, `vitality`, `shell_points`, `shell_points_cap`, `effects`, `injuries`

**Inside `effects[]`** `key`, `name`, `grace`, `triggered`, `armed`, `immune`, `advice`

**Inside `injuries[]`** `name`, `points`, `count`

**Possible game errors** `not_in_game`

## Command get_temperature

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

No arguments.

**Return path** `internal`, `external`, `state`, `overheat_at`

**Possible game errors** `no_ship`

**Related names** [`get_beam_state`](mining.md#command-get_beam_state) · [`get_cast_quote`](nav.md#command-get_cast_quote) · [`get_shell_status`](shell.md#command-get_shell_status)

## Command list_nest

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

**Untrusted output paths** `/shells/*/name`, `/active_shell/name`, `/nest/shells/*/name`, `/nest/active_shell/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Partial result** `shells`, `active_shell`, `crowned_count`, `crowned_limit`, `module_id`

The nest read adds the module ID to a flat snapshot. The active shell and roster rows have different fields.

**Inside `shells[]`** `item_id`, `type_id`, `name`, `crowned`, `yours`

**Inside `active_shell`** `item_id`, `type_id`, `name`, `crowned`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_your_nest`

## Command rename_shell

`character` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`NEST_OFFERS_IT`](conditions.md#nest_offers_it)

**Untrusted output paths** `/shells/*/name`, `/active_shell/name`, `/nest/shells/*/name`, `/nest/active_shell/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |
| `name` | `str` | Required | `max_length=100` |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Reads for `item_id`** [`list_nest`](shell.md#command-list_nest)

**Compatibility** The Cycle 8 implementation routes to a refusal with NotOffered. Do not assume a successful result.

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_your_nest`, `refused`

## Command sedate_shell

`character` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`NEST_OFFERS_IT`](conditions.md#nest_offers_it)

**Untrusted output paths** `/shells/*/name`, `/active_shell/name`, `/nest/shells/*/name`, `/nest/active_shell/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Reads for `item_id`** [`list_nest`](shell.md#command-list_nest)

**Compatibility** The Cycle 8 implementation routes to a refusal with NotOffered. Do not assume a successful result.

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_your_nest`, `refused`

## Command store_shell_in_nest

`cargo` scope · `act` effect · 20 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

**Untrusted output paths** `/shells/*/name`, `/active_shell/name`, `/nest/shells/*/name`, `/nest/active_shell/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Reads for `item_id`** [`list_cargo`](cargo.md#command-list_cargo) · [`list_nest`](shell.md#command-list_nest)

**Partial result** `issued`, `pending`, `settled`, `nest`

The action places the refreshed snapshot under nest. Check settled separately from pending.

**Inside `nest`** `shells`, `active_shell`, `crowned_count`, `crowned_limit`, `module_id`

**Inside `nest.shells[]`** `item_id`, `type_id`, `name`, `crowned`, `yours`

**Inside `nest.active_shell`** `item_id`, `type_id`, `name`, `crowned`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_your_nest`

## Command take_shell_from_nest

`cargo` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`NEST_OFFERS_IT`](conditions.md#nest_offers_it)

**Untrusted output paths** `/shells/*/name`, `/active_shell/name`, `/nest/shells/*/name`, `/nest/active_shell/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Reads for `item_id`** [`list_nest`](shell.md#command-list_nest)

**Compatibility** The Cycle 8 implementation routes to a refusal with NotOffered. Do not assume a successful result.

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_your_nest`, `refused`

**Related names** [`activate_shell`](shell.md#command-activate_shell) · [`store_shell_in_nest`](shell.md#command-store_shell_in_nest)

## Command uncrown_shell

`character` scope · `value` effect · 20 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

**Untrusted output paths** `/shells/*/name`, `/active_shell/name`, `/nest/shells/*/name`, `/nest/active_shell/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `item_id` | `int` | Required | — |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Reads for `item_id`** [`list_nest`](shell.md#command-list_nest)

**Partial result** `issued`, `pending`, `settled`, `nest`

The action places the refreshed snapshot under nest. Check settled separately from pending.

**Inside `nest`** `shells`, `active_shell`, `crowned_count`, `crowned_limit`, `module_id`

**Inside `nest.shells[]`** `item_id`, `type_id`, `name`, `crowned`, `yours`

**Inside `nest.active_shell`** `item_id`, `type_id`, `name`, `crowned`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_your_nest`

## Event shell_injured

`observe` scope · `read` effect

Injury increased. Compare the current total with the shell cap in get_shell_status.

**Producer** The shell watcher compares successive status samples at 1 s intervals.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `shell_points` | `int` | Required | — |
| `shell_points_cap` | `int` | Required | — |

## Event status_effect_armed

`observe` scope · `read` effect

The underlying condition began and the grace counter started rising. Injury can still be avoided at this stage.

**Producer** The shell watcher compares successive status samples at 1 s intervals.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `key` | `str` | Required | — |
| `name` | `str` | Required | — |
| `grace` | `float` | Required | — |

## Event status_effect_disarmed

`observe` scope · `read` effect

The cause ended and the counter is draining. Injury can continue while triggered remains true.

**Producer** The shell watcher compares successive status samples at 1 s intervals.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `key` | `str` | Required | — |
| `name` | `str` | Required | — |
| `grace` | `float` | Required | — |
| `triggered` | `bool` | Required | — |

## Event status_effect_triggered

`observe` scope · `read` effect

The grace counter reached its trigger. Already active effects require a get_shell_status snapshot.

**Producer** The shell watcher compares successive status samples at 1 s intervals.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `key` | `str` | Required | — |
| `name` | `str` | Required | — |
