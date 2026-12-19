# dapp

[Directory](README.md) · Build 3869583 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command preview_dapp_transaction

`wallet` scope · `act` effect · 40 s budget

**Declared conditions** [`BLOCKCHAIN_IN_CLIENT`](conditions.md#blockchain_in_client)

**Untrusted output paths** `/error`, `/objects/*/type`, `/events/*`, `/balance_changes/*/coin_type`, `/your_outflows`, `/your_objects_leaving/*/type`, `/keys_touched/*/type`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `transaction` | `str` | Required | `max_length=200000` |

**Partial result** `succeeds`, `error`, `gas`, `balance_changes`, `your_outflows`, `objects`, `your_objects_leaving`, `keys_touched`, `events`

The simulation separates balance changes, outgoing objects and affected keys. Event summaries contain type names. A simulated success cannot establish execution.

**Inside `balance_changes[]`** `owner`, `coin_type`, `amount`

**Inside `objects[]`** `object_id`, `change`, `type`, `owner`

**Inside `your_objects_leaving[]`** `object_id`, `type`, `to`

**Inside `keys_touched[]`** `object_id`, `type`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `bad_transaction`, `blockchain_off`, `chain_reply`, `too_many_changes`, `wallet_refused`

**Reason prefixes** `chain_`

**Related names** [`sign_dapp_transaction`](dapp.md#command-sign_dapp_transaction)

## Command sign_dapp_message

`wallet` scope · `act` effect · 20 s budget

**Declared conditions** [`BLOCKCHAIN_IN_CLIENT`](conditions.md#blockchain_in_client)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `message` | `str` | Required | `max_length=10000` |

**Return path** `bytes`, `signature`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `blockchain_off`, `wallet_refused`

## Command sign_dapp_transaction

`wallet` scope · `value` effect · 60 s budget

**Declared conditions** [`BLOCKCHAIN_IN_CLIENT`](conditions.md#blockchain_in_client)

**Untrusted output paths** `/effects`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `transaction` | `str` | Required | `max_length=200000` |
| `execute` | `bool` | `true` | — |
| `limits` | `str` | `""` | `max_length=2000` |

**Return path** `digest`, `succeeded`, `effects`

**Return path** `bytes`, `signature`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `bad_limits`, `blockchain_off`, `objects_leaving`, `over_limit`, `uses_your_caps`, `wallet_refused`, `would_fail`

**Related names** [`get_character_sheet`](shell.md#command-get_character_sheet)
