# chat

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Event chat_message

`chat` scope · `read` effect

**Untrusted output paths** `/sender`, `/text`

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `channel` | `str` | Required | — |
| `sender_id` | `int` | Required | — |
| `sender` | `str` | Required | — |
| `text` | `str` | Required | — |
