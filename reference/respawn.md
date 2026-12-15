# respawn

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command get_respawn_state

`observe` scope · `read` effect · 10 s budget

No arguments.

## Command respawn_at

`character` scope · `act` effect · 10 s budget

**Declared conditions** `RESPAWN_MAP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `solar_system_id` | `int` | Required | — |
| `spawn_index` | `int` | `0` | `minimum=0` |
| `method_index` | `int` | `-1` | `minimum=-1` |

## Command sever_connection

`character` scope · `act` effect · 10 s budget

**Declared conditions** `DEATH_SCREEN`

No arguments.

## Event death_screen

`observe` scope · `read` effect

**Untrusted output paths** `/cause`

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `title` | `str` | Required | — |
| `solar_system_name` | `str` | Required | — |
| `cause` | `str` | Required | — |

## Event respawn_map

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `available` | `int` | Required | — |
