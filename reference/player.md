# player

[Directory](README.md) · Build 3869583 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command ask_player

`player` scope · `act` effect · 120 s budget · Detached

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `question` | `str` | Required | `max_length=300` |
| `options` | `list[str]` | Omit | `min_items=2`, `max_items=4`, `max_length=40`, `unique=true` |

**Partial result** `outcome`, `answer`

The deferred reply pairs the outcome with a nullable answer. Expiry is distinct from a selected option.

## Command notify_player

`player` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `text` | `str` | Required | `max_length=500` |

**Return path** `shown`
