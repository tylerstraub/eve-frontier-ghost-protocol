# chain

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command build_move_call

`observe` scope · `read` effect · 30 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `target` | `str` | Required | `max_length=300` |
| `arguments` | `list[str]` | Omit | `max_items=32`, `max_length=500` |
| `type_arguments` | `list[str]` | Omit | `max_items=8`, `max_length=300` |

**Return path** `transaction`, `spends`

**Possible game errors** `bad_target`, `bad_argument`

**Related names** [`get_structure_chain`](chain.md#command-get_structure_chain) · [`preview_dapp_transaction`](dapp.md#command-preview_dapp_transaction) · [`sign_dapp_transaction`](dapp.md#command-sign_dapp_transaction)

## Command find_services

`observe` scope · `read` effect · 30 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

**Untrusted output paths** `/services/*/name`, `/services/*/dapp_url`, `/services/*/extension`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `distance` | `float` | `250000.0` | `minimum=1.0`, `maximum=250000.0` |

**Return path** `services`, `searched`

**Related names** [`get_structure_chain`](chain.md#command-get_structure_chain)

## Command get_chain_account

`observe` scope · `read` effect · 30 s budget

**Untrusted output paths** `/coins/*/coin_type`

No arguments.

**Partial result** `wallet_address`, `character_object_id`, `character_owner_cap_id`, `owner_caps`, `coins`, `truncated`

**Inside `coins[]`** `coin_type`, `balance`, `in_objects`, `objects`

**Related names** [`build_move_call`](chain.md#command-build_move_call)

## Command get_structure_chain

`observe` scope · `read` effect · 30 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

**Untrusted output paths** `/name`, `/description`, `/dapp_url`, `/extension`, `/owner/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Partial result** `ball_id`, `item_id`, `owner`

**Possible game errors** `unknown_object`

## Command publish_move_package

`wallet` scope · `value` effect · 90 s budget

**Declared conditions** [`BLOCKCHAIN_IN_CLIENT`](conditions.md#blockchain_in_client)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `modules` | `list[str]` | Required | `min_items=1`, `max_items=64`, `max_length=400000` |
| `dependencies` | `list[str]` | Required | `max_items=64`, `max_length=70` |

**Partial result** `package_id`, `upgrade_cap_id`

**Possible game errors** `no_wallet`

## Command read_dapp_page

`observe` scope · `read` effect · 40 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

**Untrusted output paths** `/url`, `/title`, `/text`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`find_services`](chain.md#command-find_services) · [`list_nearby`](nav.md#command-list_nearby)

**Return path** `ball_id`, `url`, `title`, `text`, `truncated`

**Possible game errors** `unknown_object`, `no_dapp_url`, `bad_url`

**Related names** [`preview_dapp_transaction`](dapp.md#command-preview_dapp_transaction)

## Command set_structure_extension

`wallet` scope · `value` effect · 60 s budget

**Declared conditions** [`BLOCKCHAIN_IN_CLIENT`](conditions.md#blockchain_in_client)

**Untrusted output paths** `/extension`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `action` | `str` | `"authorize"` | `choices=["authorize", "revoke", "freeze"]` |
| `extension_type` | `str` | `""` | `max_length=300` |

**Reads for `item_id`** [`list_my_structures`](build.md#command-list_my_structures)

**Partial result** `item_id`, `settled`, `extension`, `extension_frozen`

**Possible game errors** `unknown_action`, `bad_type`, `unknown_structure`, `not_extensible`, `already_frozen`, `no_extension`, `confirm_freeze`

**Related names** [`get_structure_chain`](chain.md#command-get_structure_chain)
