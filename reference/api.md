# api

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command available_commands

`observe` scope · `read` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `only_available` | `bool` | `false` | — |

## Command clear_lines

`ui` scope · `act` effect · 10 s budget

No arguments.

## Command draw_line

`ui` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `x1` | `float` | Required | — |
| `y1` | `float` | Required | — |
| `z1` | `float` | Required | — |
| `x2` | `float` | Required | — |
| `y2` | `float` | Required | — |
| `z2` | `float` | Required | — |
| `color` | `str` | `"#ffcc00"` | `max_length=9` |
| `width` | `float` | `2.0` | `minimum=0.5`, `maximum=12.0` |
| `seconds` | `float` | `2.0` | `minimum=0.05`, `maximum=30.0` |
| `key` | `str` | `""` | `max_length=64` |

## Command get_render_off

`observe` scope · `read` effect · 10 s budget

No arguments.

## Command get_view

`observe` scope · `read` effect · 10 s budget

No arguments.

## Command list_keys

`observe` scope · `read` effect · 10 s budget

No arguments.

## Command open_view

`ui` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `view` | `str` | Required | `choices=["inflight", "system_view", "starmap_new", "character_sheet"]` |
| `tab` | `str` | `""` | `choices=["", "character", "shell", "combat_log", "wallet"]` |

## Command press_key

`ui` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `name` | `str` | Required | — |

## Command set_render_off

`ui` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `on` | `bool` | Required | — |
