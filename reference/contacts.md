# contacts

[Directory](README.md) · Build 3862672 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command add_contact

`social` scope · `act` effect · 20 s budget

**Untrusted output paths** `/personal/*/name`, `/tribe/*/name`, `/blocked/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |
| `watchlist` | `bool` | `false` | — |
| `notify` | `bool` | `false` | — |
| `message` | `str` | `""` | `max_length=120` |

**Partial result** `labels`, `personal`, `tribe`, `blocked`

The settlement check reads the full contact book on success. A missing online status can be unknown.

**Inside `labels[]`** `label_id`, `name`

**Inside `personal[]`** `character_id`, `watchlist`, `online`, `labels`, `name`

**Inside `tribe[]`** `owner_id`, `name`

**Inside `blocked[]`** `owner_id`, `name`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_changed`, `refused`

**Related names** [`answer_prompt`](prompts.md#command-answer_prompt)

## Command block_contact

`social` scope · `act` effect · 20 s budget

**Untrusted output paths** `/personal/*/name`, `/tribe/*/name`, `/blocked/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |
| `blocked` | `bool` | `true` | — |

**Partial result** `labels`, `personal`, `tribe`, `blocked`

The settlement check reads the full contact book on success. A missing online status can be unknown.

**Inside `labels[]`** `label_id`, `name`

**Inside `personal[]`** `character_id`, `watchlist`, `online`, `labels`, `name`

**Inside `tribe[]`** `owner_id`, `name`

**Inside `blocked[]`** `owner_id`, `name`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_changed`

## Command edit_contact

`social` scope · `act` effect · 20 s budget

**Untrusted output paths** `/personal/*/name`, `/tribe/*/name`, `/blocked/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |
| `watchlist` | `bool` | `false` | — |

**Reads for `character_id`** [`list_contacts`](contacts.md#command-list_contacts)

**Partial result** `labels`, `personal`, `tribe`, `blocked`

The settlement check reads the full contact book on success. A missing online status can be unknown.

**Inside `labels[]`** `label_id`, `name`

**Inside `personal[]`** `character_id`, `watchlist`, `online`, `labels`, `name`

**Inside `tribe[]`** `owner_id`, `name`

**Inside `blocked[]`** `owner_id`, `name`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_changed`

## Command find_character

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/characters/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `name` | `str` | Required | `max_length=37` |
| `exact` | `bool` | `false` | — |

**Return path** `characters`

**Inside `characters[]`** `character_id`, `name`

**Possible game errors** `name_too_short`

**Related names** [`add_contact`](contacts.md#command-add_contact) · [`give_money`](wallet.md#command-give_money)

## Command list_contacts

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/personal/*/name`, `/tribe/*/name`, `/blocked/*/name`, `/labels/*/name`, `/personal/*/labels`

No arguments.

**Return path** `labels`, `personal`, `tribe`, `blocked`

**Inside `labels[]`** `label_id`, `name`

**Inside `personal[]`** `character_id`, `watchlist`, `online`, `labels`, `name`

**Inside `tribe[]`** `owner_id`, `name`

**Inside `blocked[]`** `owner_id`, `name`

## Command manage_contact_labels

`social` scope · `act` effect · 20 s budget

**Untrusted output paths** `/personal/*/name`, `/tribe/*/name`, `/blocked/*/name`, `/labels/*/name`, `/personal/*/labels`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `action` | `str` | Required | `choices=["create", "rename", "delete", "assign", "remove"]` |
| `label_id` | `int` | `0` | `minimum=0` |
| `name` | `str` | `""` | `max_length=100` |
| `character_ids` | `list[int]` | Omit | `max_items=50`, `unique=true` |

**Reads for `label_id`** [`list_contacts`](contacts.md#command-list_contacts)

**Partial result** `labels`, `personal`, `tribe`, `blocked`

The settlement check reads the full contact book on success. A missing online status can be unknown.

**Inside `labels[]`** `label_id`, `name`

**Inside `personal[]`** `character_id`, `watchlist`, `online`, `labels`, `name`

**Inside `tribe[]`** `owner_id`, `name`

**Inside `blocked[]`** `owner_id`, `name`

**Possible game errors** `unknown_action`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_changed`

**Related names** [`list_contacts`](contacts.md#command-list_contacts)

## Command remove_contact

`social` scope · `act` effect · 20 s budget

**Untrusted output paths** `/personal/*/name`, `/tribe/*/name`, `/blocked/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |

**Reads for `character_id`** [`list_contacts`](contacts.md#command-list_contacts)

**Partial result** `labels`, `personal`, `tribe`, `blocked`

The settlement check reads the full contact book on success. A missing online status can be unknown.

**Inside `labels[]`** `label_id`, `name`

**Inside `personal[]`** `character_id`, `watchlist`, `online`, `labels`, `name`

**Inside `tribe[]`** `owner_id`, `name`

**Inside `blocked[]`** `owner_id`, `name`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_changed`

## Command set_tribe_contact

`social` scope · `act` effect · 20 s budget

**Untrusted output paths** `/personal/*/name`, `/tribe/*/name`, `/blocked/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |
| `add` | `bool` | `true` | — |

**Partial result** `labels`, `personal`, `tribe`, `blocked`

The settlement check reads the full contact book on success. A missing online status can be unknown.

**Inside `labels[]`** `label_id`, `name`

**Inside `personal[]`** `character_id`, `watchlist`, `online`, `labels`, `name`

**Inside `tribe[]`** `owner_id`, `name`

**Inside `blocked[]`** `owner_id`, `name`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_changed`
