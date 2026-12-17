# account

[Directory](README.md) · Build 3862672 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command enter_game

`character` scope · `act` effect · 10 s budget

**Declared conditions** [`NOT_IN_GAME`](conditions.md#not_in_game)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |

**Reads for `character_id`** [`list_characters`](account.md#command-list_characters)

**Return path** `issued`, `pending`, `character_id`

**Possible game errors** `already_in_game`, `unknown_character`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `disconnected`, `not_logged_in`

**Related names** [`get_ship_state`](nav.md#command-get_ship_state)

## Command list_characters

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/characters/*/name`

No arguments.

**Return path** `in_game`, `characters`

**Inside `characters[]`** `character_id`, `name`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `disconnected`, `not_logged_in`
