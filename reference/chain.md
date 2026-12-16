# chain

[Directory](README.md) · Build 3856649 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command build_move_call

`observe` scope · `read` effect · 30 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `target` | `str` | Required | `max_length=300` |
| `arguments` | `list[str]` | Omit | `max_items=32`, `max_length=500` |
| `type_arguments` | `list[str]` | Omit | `max_items=8`, `max_length=300` |

**Return path** `transaction`, `spends`

**Possible game errors** `bad_target`, `bad_argument`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `chain_reply`, `no_chain_character`, `too_many_changes`

**Reason prefixes** `chain_`

**Related names** [`get_structure_chain`](chain.md#command-get_structure_chain) · [`preview_dapp_transaction`](dapp.md#command-preview_dapp_transaction) · [`sign_dapp_transaction`](dapp.md#command-sign_dapp_transaction)

## Command find_services

`observe` scope · `read` effect · 30 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

**Untrusted output paths** `/services/*/name`, `/services/*/dapp_url`, `/services/*/extension`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `distance` | `float` | `250000.0` | `minimum=1.0`, `maximum=250000.0` |

**Return path** `services`, `searched`

**Inside `services[]`** `ball_id`, `item_id`, `type_name`, `distance`, `owner_id`, `kind`, `status`, `extension`, `extension_frozen`, `name`, `dapp_url`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `chain_reply`, `no_chain_character`, `too_many_changes`

**Reason prefixes** `chain_`

**Related names** [`get_structure_chain`](chain.md#command-get_structure_chain)

## Command get_chain_account

`observe` scope · `read` effect · 30 s budget

**Untrusted output paths** `/coins/*/coin_type`

No arguments.

**Partial result** `wallet_address`, `character_object_id`, `character_owner_cap_id`, `owner_caps`, `coins`, `truncated`

Account resolution groups coin objects by type and reports ownership capabilities separately. Check truncation before summing balances.

**Inside `coins[]`** `coin_type`, `balance`, `in_objects`, `objects`

**Inside `owner_caps[]`** `cap_id`, `kind`, `object_id`, `item_id`

**Inside `coins[].objects[]`** `object_id`, `balance`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `chain_reply`, `too_many_changes`

**Reason prefixes** `chain_`

**Related names** [`build_move_call`](chain.md#command-build_move_call)

## Command get_structure_chain

`observe` scope · `read` effect · 30 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

**Untrusted output paths** `/name`, `/description`, `/dapp_url`, `/extension`, `/owner/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Partial result** `ball_id`, `item_id`, `owner`, `object_id`, `kind`, `world_package`, `status`, `extension`, `extension_frozen`, `name`, `description`, `dapp_url`, `inventories`

The public projection removes internal structure and owner capability data. Owner lookup and inventory details can be incomplete.

**Inside `owner`** `character_id`, `name`, `wallet_address`

**Inside `inventories[]`** `inventory`, `used`, `capacity`, `items`

**Inside `inventories[].items[]`** `type_id`, `type_name`, `quantity`

**Possible game errors** `unknown_object`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `chain_reply`, `no_chain_character`, `not_on_chain`, `too_many_changes`

**Reason prefixes** `chain_`

## Command publish_move_package

`wallet` scope · `value` effect · 90 s budget

**Declared conditions** [`BLOCKCHAIN_IN_CLIENT`](conditions.md#blockchain_in_client)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `modules` | `list[str]` | Required | `min_items=1`, `max_items=64`, `max_length=400000` |
| `dependencies` | `list[str]` | Required | `max_items=64`, `max_length=70` |

**Partial result** `package_id`, `upgrade_cap_id`, `digest`, `succeeded`

The execution result is augmented with identifiers found among created objects. Verify success before using either identifier.

**Possible game errors** `no_wallet`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `blockchain_off`, `chain_reply`, `too_many_changes`, `wallet_refused`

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

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `chain_reply`, `no_chain_character`, `not_on_chain`, `too_many_changes`

**Reason prefixes** `chain_`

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

**Partial result** `item_id`, `settled`, `extension`, `extension_frozen`, `digest`, `succeeded`

Transaction success and the later structure read have separate flags. Indexing can lag execution.

**Possible game errors** `unknown_action`, `bad_type`, `unknown_structure`, `not_extensible`, `already_frozen`, `no_extension`, `confirm_freeze`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `blockchain_off`, `chain_reply`, `no_chain_character`, `not_on_chain`, `too_many_changes`, `wallet_refused`

**Reason prefixes** `chain_`

**Related names** [`get_structure_chain`](chain.md#command-get_structure_chain)
