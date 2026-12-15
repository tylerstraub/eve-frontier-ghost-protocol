# messages

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command list_game_messages

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/messages/*/text`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `limit` | `int` | `20` | `minimum=1` |

## Command list_notifications

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/notifications/*/subject`, `/notifications/*/body`

No arguments.

## Event game_message

`observe` scope · `read` effect

**Untrusted output paths** `/text`

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `kind` | `str` | Required | — |
| `text` | `str` | Required | — |

## Event notification

`observe` scope · `read` effect

**Untrusted output paths** `/subject`, `/body`

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `subject` | `str` | Required | — |
| `body` | `str` | Required | — |

## Event server_shutdown

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `at` | `float` | Required | — |
| `seconds_left` | `float` | Required | — |
