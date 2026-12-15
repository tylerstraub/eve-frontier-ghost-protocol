# contacts

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command add_contact

`social` scope · `act` effect · 20 s budget

**Untrusted output paths** `/personal/*/name`, `/tribe/*/name`, `/blocked/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |
| `watchlist` | `bool` | `false` | — |
| `notify` | `bool` | `false` | — |
| `message` | `str` | `""` | `max_length=120` |

## Command block_contact

`social` scope · `act` effect · 20 s budget

**Untrusted output paths** `/personal/*/name`, `/tribe/*/name`, `/blocked/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |
| `blocked` | `bool` | `true` | — |

## Command edit_contact

`social` scope · `act` effect · 20 s budget

**Untrusted output paths** `/personal/*/name`, `/tribe/*/name`, `/blocked/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |
| `watchlist` | `bool` | `false` | — |

## Command find_character

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/characters/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `name` | `str` | Required | `max_length=37` |
| `exact` | `bool` | `false` | — |

## Command list_contacts

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/personal/*/name`, `/tribe/*/name`, `/blocked/*/name`, `/labels/*/name`, `/personal/*/labels`

No arguments.

## Command manage_contact_labels

`social` scope · `act` effect · 20 s budget

**Untrusted output paths** `/personal/*/name`, `/tribe/*/name`, `/blocked/*/name`, `/labels/*/name`, `/personal/*/labels`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `action` | `str` | Required | `choices=["create", "rename", "delete", "assign", "remove"]` |
| `label_id` | `int` | `0` | `minimum=0` |
| `name` | `str` | `""` | `max_length=100` |
| `character_ids` | `list[int]` | Omit | `max_items=50`, `unique=true` |

## Command remove_contact

`social` scope · `act` effect · 20 s budget

**Untrusted output paths** `/personal/*/name`, `/tribe/*/name`, `/blocked/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |

## Command set_tribe_contact

`social` scope · `act` effect · 20 s budget

**Untrusted output paths** `/personal/*/name`, `/tribe/*/name`, `/blocked/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |
| `add` | `bool` | `true` | — |
