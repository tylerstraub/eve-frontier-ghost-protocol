# chain

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command build_move_call

`observe` scope · `read` effect · 30 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `target` | `str` | Required | `max_length=300` |
| `arguments` | `list[str]` | Omit | `max_items=32`, `max_length=500` |
| `type_arguments` | `list[str]` | Omit | `max_items=8`, `max_length=300` |

## Command find_services

`observe` scope · `read` effect · 30 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/services/*/name`, `/services/*/dapp_url`, `/services/*/extension`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `distance` | `float` | `250000.0` | `minimum=1.0`, `maximum=250000.0` |

## Command get_chain_account

`observe` scope · `read` effect · 30 s budget

**Untrusted output paths** `/coins/*/coin_type`

No arguments.

## Command get_structure_chain

`observe` scope · `read` effect · 30 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/name`, `/description`, `/dapp_url`, `/extension`, `/owner/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command publish_move_package

`wallet` scope · `value` effect · 90 s budget

**Declared conditions** `BLOCKCHAIN_IN_CLIENT`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `modules` | `list[str]` | Required | `min_items=1`, `max_items=64`, `max_length=400000` |
| `dependencies` | `list[str]` | Required | `max_items=64`, `max_length=70` |

## Command read_dapp_page

`observe` scope · `read` effect · 40 s budget

**Declared conditions** `SPACE`

**Untrusted output paths** `/url`, `/title`, `/text`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command set_structure_extension

`wallet` scope · `value` effect · 60 s budget

**Declared conditions** `BLOCKCHAIN_IN_CLIENT`

**Untrusted output paths** `/extension`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `action` | `str` | `"authorize"` | `choices=["authorize", "revoke", "freeze"]` |
| `extension_type` | `str` | `""` | `max_length=300` |
