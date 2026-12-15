# ghosts

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command create_ghost

`character` scope · `act` effect · 120 s budget · Detached

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `name` | `str` | Required | `max_length=37` |
| `start_mode` | `str` | Required | `choices=["creche", "solo"]` |
| `group_id` | `int` | `0` | — |

**Reads for `start_mode`** [`list_ghost_starts`](ghosts.md#command-list_ghost_starts)

`group_id` — Zero selects the first region.

**Reads for `group_id`** [`list_ghost_starts`](ghosts.md#command-list_ghost_starts)

**Partial result** `outcome`, `name`, `start_mode`

**Possible game errors** `invalid_name`, `cannot_create`, `unknown_start`, `unknown_region`

**Related names** [`list_ghost_starts`](ghosts.md#command-list_ghost_starts)

## Command list_ghost_starts

`observe` scope · `read` effect · 10 s budget

No arguments.

**Return path** `can_create`, `why_not`, `starts`, `regions`, `ghosts`, `max_ghosts`, `created_today`, `max_created_per_day`

**Related names** [`create_ghost`](ghosts.md#command-create_ghost)
