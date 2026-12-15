# scan

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command directional_scan

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `DIRECTIONAL_SCAN`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `angle` | `float` | `45.0` | `minimum=2.5`, `maximum=45.0` |
| `scan_id` | `int` | `0` | — |
| `x` | `float` | `0.0` | — |
| `y` | `float` | `0.0` | — |
| `z` | `float` | `0.0` | — |

## Command list_signatures

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

No arguments.

## Event scan_finished

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `outcome` | `str` | Required | — |
| `reason` | `str` | Required | — |
| `signatures` | `int` | Required | — |
