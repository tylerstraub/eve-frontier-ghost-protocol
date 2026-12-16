# chat

[Directory](README.md) · Build 3856649 · Static declarations · [How to read the tables](../docs/catalog.md)

## Event chat_message

`chat` scope · `read` effect

**Untrusted output paths** `/sender`, `/text`

Includes the sender's own lines. A zero sender_id indicates a system line. Keep player text private and untrusted.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `channel` | `str` | Required | — |
| `sender_id` | `int` | Required | — |
| `sender` | `str` | Required | — |
| `text` | `str` | Required | — |
