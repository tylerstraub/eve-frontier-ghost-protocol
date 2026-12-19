# wallet

[Directory](README.md) · Build 3869583 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command exchange_currency

`wallet` scope · `value` effect · 60 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `to` | `str` | Required | — |
| `amount` | `float` | Required | `minimum=0` |

**Partial result** `balance`, `eve_tokens`, `lux_per_eve_token`

The command reads the wallet after exchange. These balances describe the wallet as a whole.

**Possible game errors** `unknown_currency`, `bad_amount`, `busy`, `not_exchanged`

**Related names** [`get_wallet`](wallet.md#command-get_wallet)

## Command get_wallet

`observe` scope · `read` effect · 10 s budget

No arguments.

**Return path** `balance`, `eve_tokens`, `lux_per_eve_token`

## Command get_wallet_overview

`observe` scope · `read` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `group_id` | `int` | `0` | `minimum=0` |

`group_id` — Zero includes all groups.

**Partial result** `group`, `income`, `expenses`, `income_segments`, `expense_segments`

The overview groups income and expense segments separately. Each segment can identify another group.

**Inside `income_segments[]`** `name`, `amount`, `share`, `group_id`

**Inside `expense_segments[]`** `name`, `amount`, `share`, `group_id`

## Command give_money

`wallet` scope · `value` effect · 20 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |
| `amount` | `float` | Required | `minimum=0.1` |
| `reason` | `str` | `""` | `max_length=40` |

**Return path** `balance`

**Possible game errors** `not_sent`

## Command give_shares

`wallet` scope · `value` effect · 20 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `tribe_id` | `int` | Required | — |
| `to_id` | `int` | Required | — |
| `count` | `int` | Required | `minimum=1` |
| `from_tribe` | `bool` | `false` | — |

**Return path** `tribe_id`, `left`

**Possible game errors** `not_moved`

**Related names** [`list_shares`](wallet.md#command-list_shares)

## Command list_shares

`wallet` scope · `read` effect · 10 s budget

**Untrusted output paths** `/shares/*/owner_name`, `/shares/*/tribe_name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `view` | `str` | `"mine"` | `choices=["mine", "tribe", "shareholders"]` |

**Return path** `view`, `shares`

**Inside `shares[]`** `owner_id`, `owner_name`, `tribe_id`, `tribe_name`, `shares`

**Possible game errors** `unknown_view`

## Command list_wallet_transactions

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/transactions/*/description`, `/transactions/*/note`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `months_ago` | `int` | `0` | `minimum=0`, `maximum=5` |
| `limit` | `int` | `50` | `minimum=1`, `maximum=500` |

`months_ago` — Zero uses a rolling 30-day window. Positive values select previous calendar months.

**Return path** `transactions`, `total`

**Inside `transactions[]`** `date`, `type`, `amount`, `balance`, `description`, `note`, `_when`
