# prompts

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command answer_prompt

`observe` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `prompt_id` | `str` | Required | — |
| `option` | `str` | Required | — |

## Command list_prompts

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/prompts/*/text`

No arguments.

## Event prompt_opened

`observe` scope · `read` effect

**Untrusted output paths** `/text`

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `prompt_id` | `str` | Required | — |
| `title` | `str` | Required | — |
| `text` | `str` | Required | — |
| `options` | `str` | Required | — |
