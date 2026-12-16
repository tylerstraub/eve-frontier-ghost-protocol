# tribe

[Directory](README.md) · Build 3856649 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command answer_tribe_application

`social` scope · `act` effect · 30 s budget

**Untrusted output paths** `/mine/*/text`, `/tribe/*/text`, `/mine/*/character_name`, `/tribe/*/character_name`, `/mine/*/tribe_name`, `/tribe/*/tribe_name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `application_id` | `int` | Required | — |
| `answer` | `str` | Required | `choices=["accept", "reject", "accept_invitation", "decline_invitation", "withdraw"]` |

**Reads for `application_id`** [`list_tribe_applications`](tribe.md#command-list_tribe_applications)

**Partial result** `mine`, `tribe`, `tribe_id`

The application read adds character and tribe names to personal and tribe rows. Visibility depends on access.

**Inside `mine[]`** `application_id`, `character_id`, `tribe_id`, `status`, `text`, `character_name`, `tribe_name`

**Inside `tribe[]`** `application_id`, `character_id`, `tribe_id`, `status`, `text`, `character_name`, `tribe_name`

**Possible game errors** `unknown_answer`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_game`

**Related names** [`get_tribe`](tribe.md#command-get_tribe)

## Command apply_to_tribe

`social` scope · `act` effect · 20 s budget

**Untrusted output paths** `/mine/*/text`, `/tribe/*/text`, `/mine/*/character_name`, `/tribe/*/character_name`, `/mine/*/tribe_name`, `/tribe/*/tribe_name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `tribe_id` | `int` | Required | — |
| `text` | `str` | `""` | `max_length=1000` |

**Reads for `tribe_id`** [`get_tribe`](tribe.md#command-get_tribe)

**Partial result** `mine`, `tribe`

The application read adds character and tribe names to personal and tribe rows. Visibility depends on access.

**Inside `mine[]`** `application_id`, `character_id`, `tribe_id`, `status`, `text`, `character_name`, `tribe_name`

**Inside `tribe[]`** `application_id`, `character_id`, `tribe_id`, `status`, `text`, `character_name`, `tribe_name`

**Possible game errors** `unknown_tribe`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_game`

**Related names** [`answer_tribe_application`](tribe.md#command-answer_tribe_application)

## Command audit_tribe_member

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/entries/*/action`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |
| `days` | `int` | `7` | `minimum=1`, `maximum=365` |
| `end_days_ago` | `int` | `0` | `minimum=0` |

**Reads for `character_id`** [`list_tribe_members`](tribe.md#command-list_tribe_members)

`end_days_ago` — Zero ends the interval now.

**Return path** `entries`

**Inside `entries[]`** `when`, `action`

**Possible game errors** `npc_tribe`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_game`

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

**Partial result** `ceo_name`, `founder_name`, `tribe_id`, `name`, `ticker`, `ceo_id`, `founder_id`, `member_count`, `url`, `recruiting`, `description`, `npc`, `you_are_ceo`, `offers`, `roles`

The tribe snapshot adds CEO and founder names to current membership data. Role and offer details depend on the current tribe.

**Inside `offers`** `create`, `quit`

**Possible game errors** `not_created`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_game`

**Related names** [`get_tribe`](tribe.md#command-get_tribe)

## Command edit_tribe_details

`social` scope · `act` effect · 20 s budget

**Untrusted output paths** `/name`, `/description`, `/url`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `description` | `str` | `""` | `max_length=1000` |
| `url` | `str` | `""` | `max_length=200` |
| `applications` | `bool` | `true` | — |

**Partial result** `ceo_name`, `founder_name`, `tribe_id`, `name`, `ticker`, `ceo_id`, `founder_id`, `member_count`, `url`, `recruiting`, `description`, `npc`, `you_are_ceo`, `offers`, `roles`

The tribe snapshot adds CEO and founder names to current membership data. Role and offer details depend on the current tribe.

**Inside `offers`** `create`, `quit`

**Possible game errors** `not_changed`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_game`

## Command edit_tribe_title

`social` scope · `act` effect · 20 s budget

**Untrusted output paths** `/titles/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `title_id` | `int` | Required | — |
| `name` | `str` | `""` | `max_length=100` |
| `roles` | `list[str]` | Omit | `max_items=20` |
| `clear_roles` | `bool` | `false` | — |

**Reads for `title_id`** [`list_tribe_titles`](tribe.md#command-list_tribe_titles)

**Partial result** `titles`

The updated title list contains role assignments for each title.

**Inside `titles[]`** `title_id`, `name`, `roles`

**Possible game errors** `npc_tribe`, `unknown_title`, `unknown_role`, `not_changed`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_game`

**Related names** [`get_tribe`](tribe.md#command-get_tribe)

## Command expel_tribe_member

`social` scope · `act` effect · 30 s budget

**Untrusted output paths** `/members/*/name`, `/members/*/title`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |

**Reads for `character_id`** [`list_tribe_members`](tribe.md#command-list_tribe_members)

**Partial result** `character_id`, `result`, `members`

The action reads the member list after the change. Expulsion also identifies the affected character and result.

**Inside `members[]`** `character_id`, `title`, `last_online`, `joined`, `roles`, `titles`, `name`

**Possible game errors** `not_a_member`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_game`, `npc_tribe`

**Related names** [`dock`](nav.md#command-dock) · [`list_tribe_pending_expulsions`](tribe.md#command-list_tribe_pending_expulsions)

## Command get_tribe

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/name`, `/description`, `/url`

No arguments.

**Partial result** `ceo_name`, `founder_name`, `tribe_id`, `name`, `ticker`, `ceo_id`, `founder_id`, `member_count`, `url`, `recruiting`, `description`, `npc`, `you_are_ceo`, `offers`, `roles`

The tribe snapshot adds CEO and founder names to current membership data. Role and offer details depend on the current tribe.

**Inside `offers`** `create`, `quit`

**Possible game errors** `not_in_game`

## Command list_tribe_applications

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/mine/*/text`, `/tribe/*/text`, `/mine/*/character_name`, `/tribe/*/character_name`, `/mine/*/tribe_name`, `/tribe/*/tribe_name`

No arguments.

**Partial result** `mine`, `tribe`

The application read adds character and tribe names to personal and tribe rows. Visibility depends on access.

**Inside `mine[]`** `application_id`, `character_id`, `tribe_id`, `status`, `text`, `character_name`, `tribe_name`

**Inside `tribe[]`** `application_id`, `character_id`, `tribe_id`, `status`, `text`, `character_name`, `tribe_name`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_game`

## Command list_tribe_members

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/members/*/name`, `/members/*/title`

No arguments.

**Return path** `members`

**Inside `members[]`** `character_id`, `title`, `last_online`, `joined`, `roles`, `titles`, `name`

**Possible game errors** `npc_tribe`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_game`

**Related names** [`list_tribe_titles`](tribe.md#command-list_tribe_titles)

## Command list_tribe_pending_expulsions

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/pending/*/name`, `/pending/*/expelled_by_name`

No arguments.

**Return path** `pending`

**Inside `pending[]`** `character_id`, `name`, `expelled_by`, `expelled_by_name`

**Possible game errors** `npc_tribe`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_game`

**Related names** [`dock`](nav.md#command-dock)

## Command list_tribe_titles

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/titles/*/name`

No arguments.

**Return path** `titles`

**Inside `titles[]`** `title_id`, `name`, `roles`

**Possible game errors** `npc_tribe`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_game`

**Related names** [`set_tribe_member`](tribe.md#command-set_tribe_member)

## Command quit_tribe

`social` scope · `act` effect · 30 s budget

**Untrusted output paths** `/name`, `/description`, `/url`

No arguments.

**Partial result** `ceo_name`, `founder_name`, `tribe_id`, `name`, `ticker`, `ceo_id`, `founder_id`, `member_count`, `url`, `recruiting`, `description`, `npc`, `you_are_ceo`, `offers`, `roles`

The tribe snapshot adds CEO and founder names to current membership data. Role and offer details depend on the current tribe.

**Inside `offers`** `create`, `quit`

**Possible game errors** `not_quit`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_game`

## Command send_tribe_invitation

`social` scope · `act` effect · 20 s budget

**Untrusted output paths** `/mine/*/text`, `/tribe/*/text`, `/mine/*/character_name`, `/tribe/*/character_name`, `/mine/*/tribe_name`, `/tribe/*/tribe_name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |

**Partial result** `mine`, `tribe`

The application read adds character and tribe names to personal and tribe rows. Visibility depends on access.

**Inside `mine[]`** `application_id`, `character_id`, `tribe_id`, `status`, `text`, `character_name`, `tribe_name`

**Inside `tribe[]`** `application_id`, `character_id`, `tribe_id`, `status`, `text`, `character_name`, `tribe_name`

**Possible game errors** `not_invited`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_game`

**Related names** [`answer_tribe_application`](tribe.md#command-answer_tribe_application)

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

**Reads for `character_id`** [`list_tribe_members`](tribe.md#command-list_tribe_members)

**Partial result** `members`

The action reads the member list after the change. Expulsion also identifies the affected character and result.

**Inside `members[]`** `character_id`, `title`, `last_online`, `joined`, `roles`, `titles`, `name`

**Possible game errors** `npc_tribe`, `not_a_member`, `unknown_role`, `unknown_title`, `not_changed`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_game`

**Related names** [`get_tribe`](tribe.md#command-get_tribe) · [`list_tribe_members`](tribe.md#command-list_tribe_members) · [`list_tribe_titles`](tribe.md#command-list_tribe_titles)
