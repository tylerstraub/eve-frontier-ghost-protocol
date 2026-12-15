# account

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command enter_game

`character` scope · `act` effect · 10 s budget

**Declared conditions** `NOT_IN_GAME`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |

## Command list_characters

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/characters/*/name`

No arguments.
