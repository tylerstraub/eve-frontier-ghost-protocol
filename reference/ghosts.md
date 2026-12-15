# ghosts

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command create_ghost

`character` scope · `act` effect · 120 s budget · Detached

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `name` | `str` | Required | `max_length=37` |
| `start_mode` | `str` | Required | `choices=["creche", "solo"]` |
| `group_id` | `int` | `0` | — |

## Command list_ghost_starts

`observe` scope · `read` effect · 10 s budget

No arguments.
