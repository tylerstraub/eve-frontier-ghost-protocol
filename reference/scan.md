# scan

[Directory](README.md) · Build 3862672 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command directional_scan

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`DIRECTIONAL_SCAN`](conditions.md#directional_scan), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `angle` | `float` | `45.0` | `minimum=2.5`, `maximum=45.0` |
| `scan_id` | `int` | `0` | — |
| `x` | `float` | `0.0` | — |
| `y` | `float` | `0.0` | — |
| `z` | `float` | `0.0` | — |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

`scan_id` — Zero selects no signature.

`x` — With no signature, an all-zero vector uses the ship heading.

**Return path** `issued`, `module_id`, `angle`, `direction`

**Possible game errors** `unknown_signature`, `no_ship`

**Related names** [`list_nearby`](nav.md#command-list_nearby) · [`list_signatures`](scan.md#command-list_signatures)

## Command list_signatures

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space)

No arguments.

**Return path** `signatures`

**Inside `signatures[]`** `scan_id`, `title`, `distance`, `direction`, `radius`, `bars`, `count`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_ship`

**Related names** [`directional_scan`](scan.md#command-directional_scan) · [`jump`](nav.md#command-jump) · [`list_nearby`](nav.md#command-list_nearby)

## Event scan_finished

`observe` scope · `read` effect

Check outcome before using the count. A failed scan can still report the system's current signature count.

**Producer** The scan watcher allows 0.5 s for results to settle before reporting the signature count.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `outcome` | `str` | Required | — |
| `reason` | `str` | Required | — |
| `signatures` | `int` | Required | — |
