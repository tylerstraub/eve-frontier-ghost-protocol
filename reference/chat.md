# chat

[Directory](README.md) · Build 3862672 · Static declarations · [How to read the tables](../docs/catalog.md)

## Event chat_message

`chat` scope · `read` effect

**Untrusted output paths** `/sender`, `/text`

The declaration describes player and system lines, including self messages. A zero sender_id denotes a system line. No emitting path was located in the static review. Verify delivery independently and keep text private.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `channel` | `str` | Required | — |
| `sender_id` | `int` | Required | — |
| `sender` | `str` | Required | — |
| `text` | `str` | Required | — |
