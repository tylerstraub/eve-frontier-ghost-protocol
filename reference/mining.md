# mining

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command aim_mining

`industry` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `x` | `float` | Required | — |
| `y` | `float` | Required | — |
| `z` | `float` | Required | — |

## Command get_beam_state

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `failures_since` | `int` | `0` | `minimum=0` |

## Command get_rock_analysis

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SPACE`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |

## Command start_mining

`industry` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `module_command(start_mining)`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `ball_id` | `int` | Required | — |
| `x` | `float` | `0.0` | — |
| `y` | `float` | `0.0` | — |
| `z` | `float` | `0.0` | — |

## Command stop_mining

`industry` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

## Event beam_failed

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `reason` | `str` | Required | — |
| `module_id` | `int` | Required | — |
| `cause` | `str` | Required | — |

## Event beam_hit_changed

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `hitting` | `bool` | Required | — |
| `hit_ball_id` | `int` | Required | — |
| `reach` | `float` | Required | — |
