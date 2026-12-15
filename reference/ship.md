# ship

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command abort_self_destruct

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`, `SELF_DESTRUCTING`

No arguments.

## Command clear_spent_charges

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

## Command deploy

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `DEPLOY`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

## Command detach_section

`ship` scope · `value` effect · 10 s budget

**Declared conditions** `SPACE`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `section_id` | `int` | Required | — |
| `connector_id` | `int` | Required | — |
| `confirm` | `bool` | `false` | — |

## Command get_room_ammo

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

## Command get_ship_stats

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SHIP`

No arguments.

## Command get_transponder_mode

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SHIP`, `TRANSPONDER`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

## Command get_vitals

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SHIP`

No arguments.

## Command install_exterior_module

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `section_id` | `int` | Required | — |
| `x` | `int` | Required | — |
| `y` | `int` | Required | — |
| `level` | `int` | Required | — |
| `facing` | `str` | Required | — |
| `quarter_turns` | `int` | `0` | `minimum=0`, `maximum=3` |

## Command install_module

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `section_id` | `int` | Required | — |
| `x` | `int` | Required | — |
| `y` | `int` | Required | — |
| `rotation` | `int` | `0` | — |
| `level` | `int` | `0` | — |
| `tip_x` | `int` | `0` | — |
| `tip_y` | `int` | `0` | — |

## Command link_modules

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `source_id` | `int` | Required | — |
| `target_id` | `int` | Required | — |
| `swap_off` | `int` | `0` | `minimum=0` |

## Command list_abilities

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SHIP`

No arguments.

## Command list_charges

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SHIP`, `CHARGES`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

## Command list_exterior_spots

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `section_id` | `int` | `0` | `minimum=0` |
| `offset` | `int` | `0` | `minimum=0` |

## Command list_fit_spots

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `section_id` | `int` | `0` | `minimum=0` |
| `level` | `int` | `-1` | `minimum=-1` |
| `offset` | `int` | `0` | `minimum=0` |
| `tipped` | `bool` | `false` | — |

## Command list_hardpoints

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `HARDPOINTS`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |

## Command list_module_links

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `source_id` | `int` | `0` | `minimum=0` |

## Command list_modules

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `SHIP`

No arguments.

## Command list_sections

`observe` scope · `read` effect · 10 s budget

No arguments.

## Command load_charge

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`, `module_command(load_charge)`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `type_id` | `int` | Required | — |

## Command load_turret_from_rack

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

## Command move_module

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `section_id` | `int` | Required | — |
| `x` | `int` | Required | — |
| `y` | `int` | Required | — |
| `rotation` | `int` | `0` | — |
| `level` | `int` | `0` | — |
| `tip_x` | `int` | `0` | — |
| `tip_y` | `int` | `0` | — |

## Command refuel

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | `0` | `minimum=0` |
| `amount` | `int` | `0` | `minimum=0` |
| `type_id` | `int` | `0` | `minimum=0` |

## Command rename_ship

`ship` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `name` | `str` | Required | `max_length=20` |

## Command self_destruct

`ship` scope · `value` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `confirm` | `bool` | Required | — |

## Command set_module_online

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`, `SHIP_POWERED`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `online` | `bool` | `true` | — |

## Command set_room_ammo

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `type_id` | `int` | Required | — |

## Command set_root_section

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `section_id` | `int` | Required | — |

## Command set_ship_power

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `on` | `bool` | Required | — |

## Command set_transponder_mode

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`, `TRANSPONDER`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `channel` | `str` | Required | — |
| `code` | `str` | `""` | — |

## Command show_info

`observe` scope · `read` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `type_id` | `int` | `0` | — |
| `item_id` | `int` | `0` | — |
| `ball_id` | `int` | `0` | — |
| `storage_id` | `int` | `0` | `minimum=0` |

## Command swap_worn_charges

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

## Command uninstall_module

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

## Command unlink_modules

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `source_id` | `int` | Required | — |
| `target_id` | `int` | Required | — |

## Command unload_charge

`ship` scope · `act` effect · 10 s budget

**Declared conditions** `SHIP`, `module_command(unload_charge)`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

## Command use_item

`ship` scope · `value` effect · 10 s budget

**Declared conditions** `SHIP`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |

## Event fuel_low

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `fuel` | `float` | Required | — |
| `fuel_capacity` | `float` | Required | — |

## Event module_empty

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `charge_type_id` | `int` | Required | — |

## Event ship_lost

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `ship_item_id` | `int` | Required | — |
