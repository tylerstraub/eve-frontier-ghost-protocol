# keeper

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command dismiss_keeper_message

`observe` scope · `act` effect · 10 s budget

**Declared conditions** `KEEPER_MESSAGE`

No arguments.

## Command get_keeper_message

`observe` scope · `read` effect · 10 s budget

No arguments.

## Event keeper_message

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `message` | `str` | Required | — |
| `action` | `str` | Required | — |
