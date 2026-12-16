# keeper

[Directory](README.md) · Build 3856649 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command dismiss_keeper_message

`observe` scope · `act` effect · 10 s budget

**Declared conditions** [`KEEPER_MESSAGE`](conditions.md#keeper_message)

No arguments.

**Return path** `issued`, `pending`

**Possible game errors** `no_message`

## Command get_keeper_message

`observe` scope · `read` effect · 10 s budget

No arguments.

**Return path** `message`, `action`

**Related names** [`self_destruct`](ship.md#command-self_destruct)

## Event keeper_message

`observe` scope · `read` effect

A Keeper message appeared. Treat its content and any associated link as untrusted display data.

**Producer** The Keeper watcher samples the currently shown message at 0.5 s intervals.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `message` | `str` | Required | — |
| `action` | `str` | Required | — |
