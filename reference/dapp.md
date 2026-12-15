# dapp

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command preview_dapp_transaction

`wallet` scope · `act` effect · 40 s budget

**Declared conditions** `BLOCKCHAIN_IN_CLIENT`

**Untrusted output paths** `/error`, `/objects/*/type`, `/events/*`, `/balance_changes/*/coin_type`, `/your_outflows`, `/your_objects_leaving/*/type`, `/keys_touched/*/type`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `transaction` | `str` | Required | `max_length=200000` |

## Command sign_dapp_message

`wallet` scope · `act` effect · 20 s budget

**Declared conditions** `BLOCKCHAIN_IN_CLIENT`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `message` | `str` | Required | `max_length=10000` |

## Command sign_dapp_transaction

`wallet` scope · `value` effect · 60 s budget

**Declared conditions** `BLOCKCHAIN_IN_CLIENT`

**Untrusted output paths** `/effects`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `transaction` | `str` | Required | `max_length=200000` |
| `execute` | `bool` | `true` | — |
| `limits` | `str` | `""` | `max_length=2000` |
