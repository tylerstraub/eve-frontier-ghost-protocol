# messages

[Directory](README.md) · Build 3856649 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command list_game_messages

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/messages/*/text`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `limit` | `int` | `20` | `minimum=1` |

**Return path** `messages`

**Inside `messages[]`** `time`, `kind`, `text`

**Related names** [`jump`](nav.md#command-jump)

## Command list_notifications

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/notifications/*/subject`, `/notifications/*/body`

No arguments.

**Return path** `notifications`

**Inside `notifications[]`** `seq`, `type_id`, `subject`, `body`

## Event game_message

`observe` scope · `read` effect

**Untrusted output paths** `/text`

One player log entry arrived. Warnings and refusal messages can help explain why an operation did not finish.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `kind` | `str` | Required | — |
| `text` | `str` | Required | — |

## Event notification

`observe` scope · `read` effect

**Untrusted output paths** `/subject`, `/body`

A notification appeared in the HUD. Its subject and body are display content.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `subject` | `str` | Required | — |
| `body` | `str` | Required | — |

## Event server_shutdown

`observe` scope · `read` effect

The at field is Unix time in seconds. Zero cancels a prior shutdown announcement. Repeated countdown notices may share the same deadline.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `at` | `float` | Required | — |
| `seconds_left` | `float` | Required | — |
