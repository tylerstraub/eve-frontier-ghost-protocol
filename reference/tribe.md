# tribe

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command answer_tribe_application

`social` scope · `act` effect · 30 s budget

**Untrusted output paths** `/mine/*/text`, `/tribe/*/text`, `/mine/*/character_name`, `/tribe/*/character_name`, `/mine/*/tribe_name`, `/tribe/*/tribe_name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `application_id` | `int` | Required | — |
| `answer` | `str` | Required | `choices=["accept", "reject", "accept_invitation", "decline_invitation", "withdraw"]` |

## Command apply_to_tribe

`social` scope · `act` effect · 20 s budget

**Untrusted output paths** `/mine/*/text`, `/tribe/*/text`, `/mine/*/character_name`, `/tribe/*/character_name`, `/mine/*/tribe_name`, `/tribe/*/tribe_name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `tribe_id` | `int` | Required | — |
| `text` | `str` | `""` | `max_length=1000` |

## Command audit_tribe_member

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/entries/*/action`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |
| `days` | `int` | `7` | `minimum=1`, `maximum=365` |
| `end_days_ago` | `int` | `0` | `minimum=0` |

## Command create_tribe

`social` scope · `value` effect · 30 s budget

**Untrusted output paths** `/name`, `/description`, `/url`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `name` | `str` | Required | `max_length=50` |
| `ticker` | `str` | Required | `max_length=5` |
| `description` | `str` | `""` | `max_length=1000` |
| `url` | `str` | `""` | `max_length=200` |
| `applications` | `bool` | `true` | — |

## Command edit_tribe_details

`social` scope · `act` effect · 20 s budget

**Untrusted output paths** `/name`, `/description`, `/url`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `description` | `str` | `""` | `max_length=1000` |
| `url` | `str` | `""` | `max_length=200` |
| `applications` | `bool` | `true` | — |

## Command edit_tribe_title

`social` scope · `act` effect · 20 s budget

**Untrusted output paths** `/titles/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `title_id` | `int` | Required | — |
| `name` | `str` | `""` | `max_length=100` |
| `roles` | `list[str]` | Omit | `max_items=20` |
| `clear_roles` | `bool` | `false` | — |

## Command expel_tribe_member

`social` scope · `act` effect · 30 s budget

**Untrusted output paths** `/members/*/name`, `/members/*/title`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |

## Command get_tribe

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/name`, `/description`, `/url`

No arguments.

## Command list_tribe_applications

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/mine/*/text`, `/tribe/*/text`, `/mine/*/character_name`, `/tribe/*/character_name`, `/mine/*/tribe_name`, `/tribe/*/tribe_name`

No arguments.

## Command list_tribe_members

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/members/*/name`, `/members/*/title`

No arguments.

## Command list_tribe_pending_expulsions

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/pending/*/name`, `/pending/*/expelled_by_name`

No arguments.

## Command list_tribe_titles

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/titles/*/name`

No arguments.

## Command quit_tribe

`social` scope · `act` effect · 30 s budget

**Untrusted output paths** `/name`, `/description`, `/url`

No arguments.

## Command send_tribe_invitation

`social` scope · `act` effect · 20 s budget

**Untrusted output paths** `/mine/*/text`, `/tribe/*/text`, `/mine/*/character_name`, `/tribe/*/character_name`, `/mine/*/tribe_name`, `/tribe/*/tribe_name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |

## Command set_tribe_member

`social` scope · `act` effect · 20 s budget

**Untrusted output paths** `/members/*/name`, `/members/*/title`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |
| `title` | `str` | `""` | `max_length=100` |
| `clear_title` | `bool` | `false` | — |
| `clear_roles` | `bool` | `false` | — |
| `roles` | `list[str]` | Omit | `max_items=20` |
| `titles` | `list[int]` | Omit | `max_items=16` |
| `clear_titles` | `bool` | `false` | — |
