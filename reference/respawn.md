# respawn

[Directory](README.md) · Build 3862672 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command get_respawn_state

`observe` scope · `read` effect · 10 s budget

No arguments.

**Return path** `phase`, `death`, `locations`

**Inside `death`** `title`, `died_at`, `solar_system_name`, `cause`

**Inside `locations[]`** `solar_system_id`, `solar_system_name`, `title`, `method`, `spawn_index`, `method_index`, `available`, `ship_type_id`

**Related names** [`respawn_at`](respawn.md#command-respawn_at) · [`sever_connection`](respawn.md#command-sever_connection)

## Command respawn_at

`character` scope · `act` effect · 10 s budget

**Declared conditions** [`RESPAWN_MAP`](conditions.md#respawn_map)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `solar_system_id` | `int` | Required | — |
| `spawn_index` | `int` | `0` | `minimum=0` |
| `method_index` | `int` | `-1` | `minimum=-1` |

**Reads for `solar_system_id`** [`get_respawn_state`](respawn.md#command-get_respawn_state)

**Reads for `spawn_index`** [`get_respawn_state`](respawn.md#command-get_respawn_state)

**Reads for `method_index`** [`get_respawn_state`](respawn.md#command-get_respawn_state)

**Return path** `issued`, `pending`, `solar_system_name`

**Possible game errors** `not_choosing`, `unknown_location`, `unavailable`

**Related names** [`get_respawn_state`](respawn.md#command-get_respawn_state)

## Command sever_connection

`character` scope · `act` effect · 10 s budget

**Declared conditions** [`DEATH_SCREEN`](conditions.md#death_screen)

No arguments.

**Return path** `issued`, `pending`

**Possible game errors** `no_death_screen`

**Related names** [`get_respawn_state`](respawn.md#command-get_respawn_state)

## Event death_screen

`observe` scope · `read` effect

**Untrusted output paths** `/cause`

A loss screen appeared. Read get_respawn_state to distinguish this stage from selection of a new location.

**Producer** The respawn watcher checks the death screen and location choices at 0.5 s intervals.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `title` | `str` | Required | — |
| `solar_system_name` | `str` | Required | — |
| `cause` | `str` | Required | — |

## Event respawn_map

`observe` scope · `read` effect

The location picker opened. The player has not necessarily selected a destination.

**Producer** The respawn watcher checks the death screen and location choices at 0.5 s intervals.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `available` | `int` | Required | — |
