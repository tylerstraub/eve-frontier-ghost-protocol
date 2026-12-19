# prompts

[Directory](README.md) · Build 3869583 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command answer_prompt

`observe` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `prompt_id` | `str` | Required | — |
| `option` | `str` | Required | — |

**Reads for `prompt_id`** [`list_prompts`](prompts.md#command-list_prompts)

**Reads for `option`** [`list_prompts`](prompts.md#command-list_prompts)

**Return path** `issued`, `pending`, `prompt_id`, `option`

**Possible game errors** `no_prompt`, `unknown_option`, `not_allowed`

**Related names** [`jump`](nav.md#command-jump) · [`list_prompts`](prompts.md#command-list_prompts)

## Command list_prompts

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/prompts/*/text`

No arguments.

**Return path** `prompts`

**Inside `prompts[]`** `prompt_id`, `title`, `text`, `options`, `answerable`, `needs_scope`, `note`

**Inside `prompts[].options[]`** `option`, `label`

**Related names** [`answer_prompt`](prompts.md#command-answer_prompt) · [`jump`](nav.md#command-jump)

## Event prompt_opened

`observe` scope · `read` effect

**Untrusted output paths** `/text`

A player decision window opened. Inspect list_prompts for current choices. Opening a prompt conveys no approval.

**Producer** The prompt watcher checks open decisions at 0.5 s intervals.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `prompt_id` | `str` | Required | — |
| `title` | `str` | Required | — |
| `text` | `str` | Required | — |
| `options` | `str` | Required | — |
