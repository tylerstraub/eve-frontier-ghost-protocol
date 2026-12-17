# ship

[Directory](README.md) · Build 3862672 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command abort_self_destruct

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship), [`SELF_DESTRUCTING`](conditions.md#self_destructing)

No arguments.

**Return path** `issued`, `pending`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_ship`

## Command clear_spent_charges

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Return path** `issued`, `pending`, `module_id`

**Possible game errors** `offline`, `nothing_spent`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_a_rack`, `unknown_module`

**Related names** [`list_charges`](ship.md#command-list_charges)

## Command deploy

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`DEPLOY`](conditions.md#deploy), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

**Reads for `module_id`** [`list_abilities`](ship.md#command-list_abilities)

**Return path** `issued`, `pending`, `module_id`, `deployed`

**Inside `deployed`** `ball_id`, `item_id`, `type_id`, `type_name`

**Possible game errors** `empty`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_ability`, `unknown_module`

**Related names** [`list_charges`](ship.md#command-list_charges) · [`load_charge`](ship.md#command-load_charge)

## Command detach_section

`ship` scope · `value` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `section_id` | `int` | Required | — |
| `connector_id` | `int` | Required | — |
| `confirm` | `bool` | `false` | — |

**Reads for `section_id`** [`list_sections`](ship.md#command-list_sections)

**Reads for `connector_id`** [`list_sections`](ship.md#command-list_sections)

**Partial result** `detached`, `sections_leaving`, `modules_leaving`, `groups_lost`, `links_cut`

The reply merges a detachment flag with a preview of the affected sections, modules, groups and links. Recheck the resulting fit.

**Inside `sections_leaving[]`** `section_id`, `name`

**Inside `modules_leaving[]`** `module_id`, `type_name`

**Possible game errors** `refused`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_ship`, `unknown_joint`

**Related names** [`merge_section`](nav.md#command-merge_section)

## Command get_room_ammo

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Return path** `module_id`, `current`, `choices`

**Inside `current`** `type_id`, `type_name`

**Inside `choices[]`** `type_id`, `type_name`, `cannot_fire`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_ammo_setting`, `unknown_module`

## Command get_ship_stats

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

No arguments.

**Return path** `sections`

**Inside `sections[]`** `title`, `stats`

**Inside `sections[].stats[]`** `label`, `value`, `max`, `text`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `ship_not_loaded`

**Related names** [`get_vitals`](ship.md#command-get_vitals)

## Command get_transponder_mode

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship), [`TRANSPONDER`](conditions.md#transponder)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

**Reads for `module_id`** [`list_abilities`](ship.md#command-list_abilities)

**Return path** `module_id`, `channel`, `code`, `channels`

**Possible game errors** `no_ability`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `unknown_module`

**Related names** [`activate_module`](combat.md#command-activate_module)

## Command get_vitals

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

No arguments.

**Partial result** `docked_point_id`, `berth_host_id`, `warping`, `warp_scrambled`, `scrambler`, `fuel`, `fuel_capacity`, `fuel_offline`, `fuel_offline_capacity`, `fuel_tanks`, `fuel_burn_per_minute`, `fuel_minutes_left`, `warp_burn_per_second`, `shield`, `shield_max`, `armor`, `armor_max`, `hull_hp`, `hull_damage`, `capacitor`, `capacitor_capacity`, `power_load`, `power_output`, `engine_output`, `engine_output_max`, `fuel_energy_rating`, `cargo_used`, `cargo_capacity`

The vitals read combines ship, tank and cargo state. The optional scrambler identifies a holding cloud only. Inspect warp_scrambled independently.

**Inside `fuel_tanks[]`** `module_id`, `type_id`, `fuel`, `capacity`, `online`

**Inside `scrambler`** `ball_id`, `distance`, `position`

**Possible game errors** `no_ship`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `ship_not_loaded`

**Related names** [`set_module_online`](ship.md#command-set_module_online)

## Command install_exterior_module

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `section_id` | `int` | Required | — |
| `x` | `int` | Required | — |
| `y` | `int` | Required | — |
| `level` | `int` | Required | — |
| `facing` | `str` | Required | — |
| `quarter_turns` | `int` | `0` | `minimum=0`, `maximum=3` |

**Reads for `item_id`** [`list_cargo`](cargo.md#command-list_cargo)

**Reads for `section_id`** [`list_exterior_spots`](ship.md#command-list_exterior_spots)

**Reads for `x`** [`list_exterior_spots`](ship.md#command-list_exterior_spots)

**Reads for `y`** [`list_exterior_spots`](ship.md#command-list_exterior_spots)

**Reads for `level`** [`list_exterior_spots`](ship.md#command-list_exterior_spots)

**Reads for `facing`** [`list_exterior_spots`](ship.md#command-list_exterior_spots)

**Reads for `quarter_turns`** [`list_exterior_spots`](ship.md#command-list_exterior_spots)

**Partial result** `issued`, `item_id`, `fitted`, `pending`, `message`, `overfilled`

The fitting check reports the observed fitted flag. A delayed change can add a message and overfilled containers. A refusal may also carry a message.

**Inside `overfilled[]`** `container_id`, `name`, `capacity`, `used`

**Possible game errors** `bad_facing`, `not_an_exterior_module`, `no_fit`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_ship`, `refused`

**Related names** [`list_exterior_spots`](ship.md#command-list_exterior_spots) · [`list_modules`](ship.md#command-list_modules) · [`press_key`](api.md#command-press_key)

## Command install_module

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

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

**Reads for `item_id`** [`list_cargo`](cargo.md#command-list_cargo)

**Reads for `section_id`** [`list_fit_spots`](ship.md#command-list_fit_spots)

**Reads for `x`** [`list_fit_spots`](ship.md#command-list_fit_spots)

**Reads for `y`** [`list_fit_spots`](ship.md#command-list_fit_spots)

**Reads for `rotation`** [`list_fit_spots`](ship.md#command-list_fit_spots)

**Reads for `level`** [`list_fit_spots`](ship.md#command-list_fit_spots)

**Reads for `tip_x`** [`list_fit_spots`](ship.md#command-list_fit_spots)

**Reads for `tip_y`** [`list_fit_spots`](ship.md#command-list_fit_spots)

**Partial result** `issued`, `item_id`, `fitted`, `pending`, `message`, `overfilled`

The fitting check reports the observed fitted flag. A delayed change can add a message and overfilled containers. A refusal may also carry a message.

**Inside `overfilled[]`** `container_id`, `name`, `capacity`, `used`

**Possible game errors** `not_an_interior_module`, `no_fit`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `bad_rotation`, `no_ship`, `refused`

**Related names** [`list_fit_spots`](ship.md#command-list_fit_spots) · [`list_modules`](ship.md#command-list_modules) · [`press_key`](api.md#command-press_key)

## Command link_modules

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `source_id` | `int` | Required | — |
| `target_id` | `int` | Required | — |
| `swap_off` | `int` | `0` | `minimum=0` |

**Reads for `source_id`** [`list_modules`](ship.md#command-list_modules)

**Reads for `target_id`** [`list_module_links`](ship.md#command-list_module_links)

`swap_off` — Zero means no link selected for displacement.

**Partial result** `committed`, `linked`, `link`, `swapped_off`

The selected link identifies its output, input and kind. A replacement can also report the displaced link.

**Inside `link`** `output_id`, `input_id`, `kind`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `already_linked`, `full`, `no_ship`, `not_a_swap`, `not_linkable`, `not_linked`, `refused`, `same_module`, `unknown_module`

**Related names** [`list_module_links`](ship.md#command-list_module_links)

## Command list_abilities

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

No arguments.

**Return path** `ship_powered`, `modules`

**Inside `modules[]`** `module_id`, `type_id`, `name`, `online`, `active`, `cooldown`, `slot_mode`, `fire_mode`, `auto_fire`, `carried_by`, `abilities`

**Inside `modules[].abilities[]`** `ability`, `usable`, `commands`, `args`, `reason`

**Inside `modules[].abilities[].args`** `module_id`, `on`, `online`

**Related names** [`activate_module`](combat.md#command-activate_module) · [`cast_abort`](nav.md#command-cast_abort) · [`cast_commit`](nav.md#command-cast_commit) · [`cast_plot`](nav.md#command-cast_plot) · [`deactivate_module`](combat.md#command-deactivate_module) · [`deploy`](ship.md#command-deploy) · [`directional_scan`](scan.md#command-directional_scan) · [`fire_weapon`](combat.md#command-fire_weapon) · [`get_cast_quote`](nav.md#command-get_cast_quote) · [`get_cast_status`](nav.md#command-get_cast_status) · [`list_cast_targets`](nav.md#command-list_cast_targets) · [`set_module_online`](ship.md#command-set_module_online) · [`start_mining`](mining.md#command-start_mining)

## Command list_charges

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship), [`CHARGES`](conditions.md#charges)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Partial result** `module_id`, `loaded`, `available`, `rack`

The charge read combines loaded and available ammunition. Rack information is conditional on rack contents.

**Inside `rack`** `slots`, `slots_used`, `capacity_m3`, `volume_used_m3`, `units`, `swap_worn`

**Inside `rack.units[]`** `item_id`, `type_id`, `type_name`, `health`, `spent`, `turret_id`

**Inside `loaded`** `type_id`, `type_name`, `quantity`, `health`

**Inside `available[]`** `type_id`, `type_name`, `quantity`, `health`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_charges`, `unknown_module`

## Command list_exterior_spots

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `section_id` | `int` | `0` | `minimum=0` |
| `offset` | `int` | `0` | `minimum=0` |

**Reads for `item_id`** [`list_cargo`](cargo.md#command-list_cargo)

`section_id` — Zero includes all sections.

**Return path** `item_id`, `count`, `spots`

**Inside `spots[]`** `section_id`, `x`, `y`, `level`, `facing`, `quarter_turns`

**Possible game errors** `not_an_exterior_module`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_ship`

**Related names** [`install_exterior_module`](ship.md#command-install_exterior_module)

## Command list_fit_spots

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |
| `section_id` | `int` | `0` | `minimum=0` |
| `level` | `int` | `-1` | `minimum=-1` |
| `offset` | `int` | `0` | `minimum=0` |
| `tipped` | `bool` | `false` | — |

**Reads for `item_id`** [`list_cargo`](cargo.md#command-list_cargo) · [`list_modules`](ship.md#command-list_modules)

`section_id` — Zero includes all sections.

**Partial result** `item_id`, `count`, `levels`, `spots`, `why`, `size`, `fitted`, `max`

A search with no spots can add size and a reason such as hull_limit, too_big, only_tipped or no_room. Limit details depend on the reason.

**Inside `levels[]`** `section_id`, `level`, `count`

**Inside `spots[]`** `section_id`, `x`, `y`, `level`, `rotation`, `tip_x`, `tip_y`

**Possible game errors** `not_an_interior_module`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_ship`

**Related names** [`install_module`](ship.md#command-install_module) · [`move_module`](ship.md#command-move_module)

## Command list_hardpoints

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`HARDPOINTS`](conditions.md#hardpoints)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |

**Reads for `item_id`** [`list_cargo`](cargo.md#command-list_cargo)

**Compatibility** This build raises removed. For hull mounting positions see list_exterior_spots.

**Possible game errors** `removed`

**Related names** [`list_exterior_spots`](ship.md#command-list_exterior_spots)

## Command list_module_links

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `source_id` | `int` | `0` | `minimum=0` |

`source_id` — Zero means no source selected.

**Reads for `source_id`** [`list_modules`](ship.md#command-list_modules)

**Return path** `modules`

**Inside `modules[]`** `module_id`, `name`, `ports`, `offline_because`, `link_mode`

**Inside `modules[].ports[]`** `kind`, `direction`, `max_links`, `used`, `required`, `linked`

**Inside `modules[].ports[].linked[]`** `module_id`, `name`

**Possible game errors** `unknown_module`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_ship`

**Related names** [`link_modules`](ship.md#command-link_modules) · [`unlink_modules`](ship.md#command-unlink_modules)

## Command list_modules

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

No arguments.

**Return path** `modules`

**Inside `modules[]`** `module_id`, `online`, `offline_reason`, `type_id`, `type_name`, `group_name`, `category_name`, `active`, `can_activate`, `ready`, `slot_online`, `power_draw`, `charge`, `reserve_fuel`, `placement`, `power_switch`, `carried_by`

**Inside `modules[].charge`** `type_id`, `type_name`, `quantity`, `health`

**Inside `modules[].reserve_fuel`** `fuel`, `capacity`

**Related names** [`activate_module`](combat.md#command-activate_module) · [`get_vitals`](ship.md#command-get_vitals) · [`list_dock_ports`](nav.md#command-list_dock_ports) · [`list_exterior_spots`](ship.md#command-list_exterior_spots) · [`list_fit_spots`](ship.md#command-list_fit_spots) · [`set_module_online`](ship.md#command-set_module_online)

## Command list_sections

`observe` scope · `read` effect · 10 s budget

No arguments.

**Return path** `sections`, `section_count`, `interior_modules`, `exterior_modules`, `exterior_limit`

**Inside `sections[]`** `section_id`, `name`, `type_id`, `type_name`, `root`, `joints`, `free_connectors`, `interior_modules`, `exterior_modules`, `load_t`, `limit_t`, `load_mark`

**Inside `sections[].joints[]`** `connector`, `section_id`, `their_connector`

**Possible game errors** `no_ship`

**Related names** [`deliver_section`](industry.md#command-deliver_section) · [`dock`](nav.md#command-dock)

## Command load_charge

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship), [`module_command(load_charge)`](conditions.md#module-load_charge)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `type_id` | `int` | Required | — |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Reads for `type_id`** [`list_charges`](ship.md#command-list_charges)

**Return path** `issued`, `pending`, `module_id`, `type_id`

**Possible game errors** `not_available`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_charges`, `unknown_module`

**Related names** [`list_charges`](ship.md#command-list_charges)

## Command load_turret_from_rack

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Return path** `issued`, `pending`, `module_id`, `rack_id`

**Possible game errors** `not_held_empty`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `unknown_module`

## Command move_module

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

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

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Reads for `section_id`** [`list_fit_spots`](ship.md#command-list_fit_spots)

**Reads for `x`** [`list_fit_spots`](ship.md#command-list_fit_spots)

**Reads for `y`** [`list_fit_spots`](ship.md#command-list_fit_spots)

**Reads for `rotation`** [`list_fit_spots`](ship.md#command-list_fit_spots)

**Reads for `level`** [`list_fit_spots`](ship.md#command-list_fit_spots)

**Reads for `tip_x`** [`list_fit_spots`](ship.md#command-list_fit_spots)

**Reads for `tip_y`** [`list_fit_spots`](ship.md#command-list_fit_spots)

**Return path** `issued`, `module_id`

**Possible game errors** `not_an_interior_module`, `no_fit`, `refused`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `bad_rotation`, `no_ship`

**Related names** [`list_fit_spots`](ship.md#command-list_fit_spots) · [`list_modules`](ship.md#command-list_modules)

## Command refuel

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | `0` | `minimum=0` |
| `amount` | `int` | `0` | `minimum=0` |
| `type_id` | `int` | `0` | `minimum=0` |

`item_id` — Zero selects fuel by type_id.

**Reads for `item_id`** [`list_cargo`](cargo.md#command-list_cargo)

`amount` — Zero requests as much as fits.

**Reads for `type_id`** [`list_cargo`](cargo.md#command-list_cargo)

**Partial result** `issued`, `pending`, `requested`, `amount`, `loads`, `item_id`, `type_id`

The reply distinguishes the requested quantity from the amount loaded. Check which item or fuel type was selected.

**Possible game errors** `no_ship`, `unknown_item`, `not_fuel`, `other_fuel`, `tank_full`

## Command rename_ship

`ship` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `name` | `str` | Required | `max_length=20` |

**Return path** `issued`, `pending`, `name`

**Possible game errors** `empty_name`, `too_long`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_ship`

## Command self_destruct

`ship` scope · `value` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `confirm` | `bool` | Required | — |

**Return path** `issued`, `pending`

**Possible game errors** `not_confirmed`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_ship`

**Related names** [`get_respawn_state`](respawn.md#command-get_respawn_state)

## Command set_module_online

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship), [`SHIP_POWERED`](conditions.md#ship_powered)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `online` | `bool` | `true` | — |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Return path** `issued`, `changed`, `module_id`, `online`

**Return path** `issued`, `changed`, `pending`, `module_id`, `requested`, `online`, `offline_reason`

**Possible game errors** `carried`, `no_switch`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `unknown_module`

**Related names** [`list_modules`](ship.md#command-list_modules)

## Command set_room_ammo

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `type_id` | `int` | Required | — |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Reads for `type_id`** [`get_room_ammo`](ship.md#command-get_room_ammo)

**Return path** `issued`, `pending`, `module_id`, `type_id`

**Possible game errors** `already_set`, `not_a_choice`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_ammo_setting`, `unknown_module`

**Related names** [`get_room_ammo`](ship.md#command-get_room_ammo)

## Command set_root_section

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `section_id` | `int` | Required | — |

**Reads for `section_id`** [`list_sections`](ship.md#command-list_sections)

**Return path** `root`, `name`

**Possible game errors** `unknown_section`, `already_root`, `refused`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_ship`

**Related names** [`list_sections`](ship.md#command-list_sections)

## Command set_ship_power

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `on` | `bool` | Required | — |

**Return path** `issued`, `changed`, `on`

**Return path** `issued`, `changed`, `pending`, `on`

**Related names** [`list_abilities`](ship.md#command-list_abilities) · [`list_modules`](ship.md#command-list_modules) · [`set_module_online`](ship.md#command-set_module_online)

## Command set_transponder_mode

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship), [`TRANSPONDER`](conditions.md#transponder)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `channel` | `str` | Required | — |
| `code` | `str` | `""` | — |

**Reads for `module_id`** [`list_abilities`](ship.md#command-list_abilities)

**Reads for `channel`** [`get_transponder_mode`](ship.md#command-get_transponder_mode)

**Return path** `issued`, `pending`, `module_id`, `channel`, `code`

**Possible game errors** `no_ability`, `unknown_channel`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `unknown_module`

**Related names** [`get_transponder_mode`](ship.md#command-get_transponder_mode)

## Command show_info

`observe` scope · `read` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `type_id` | `int` | `0` | — |
| `item_id` | `int` | `0` | — |
| `ball_id` | `int` | `0` | — |
| `storage_id` | `int` | `0` | `minimum=0` |

**Reads for `item_id`** [`list_cargo`](cargo.md#command-list_cargo) · [`list_modules`](ship.md#command-list_modules)

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby) · [`list_overview`](nav.md#command-list_overview)

**Reads for `storage_id`** [`list_nearby`](nav.md#command-list_nearby)

**Partial result** `title`, `type_id`, `item_id`, `description`, `attributes`, `properties`, `memories`

The base information page contains attributes. Item properties and memories depend on the selected item.

**Inside `attributes[]`** `name`, `value`, `attribute_id`, `raw`

**Inside `properties[]`** `name`, `value`

**Inside `memories[]`** `date`, `depth`, `description`, `memory_id`, `title`

**Inside `memories[].depth[]`** `depth`, `skill`

**Possible game errors** `one_target`, `not_yours`, `not_in_space`, `unknown_object`, `unknown_type`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_ship`

**Related names** [`list_nearby`](nav.md#command-list_nearby) · [`list_ships`](nav.md#command-list_ships) · [`list_storage`](cargo.md#command-list_storage)

## Command swap_worn_charges

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Return path** `issued`, `pending`, `module_id`

**Possible game errors** `unavailable`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_a_rack`, `unknown_module`

**Related names** [`list_charges`](ship.md#command-list_charges)

## Command uninstall_module

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Partial result** `issued`, `module_id`, `fitted`, `pending`, `message`, `overfilled`

The fitting check reports the observed fitted flag. A delayed change can add a message and overfilled containers. A refusal may also carry a message.

**Inside `overfilled[]`** `container_id`, `name`, `capacity`, `used`

**Possible game errors** `unknown_module`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `refused`

**Related names** [`list_modules`](ship.md#command-list_modules)

## Command unlink_modules

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `source_id` | `int` | Required | — |
| `target_id` | `int` | Required | — |

**Reads for `source_id`** [`list_modules`](ship.md#command-list_modules)

**Reads for `target_id`** [`list_module_links`](ship.md#command-list_module_links)

**Partial result** `committed`, `linked`, `link`, `swapped_off`

The selected link identifies its output, input and kind. A replacement can also report the displaced link.

**Inside `link`** `output_id`, `input_id`, `kind`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `already_linked`, `full`, `no_ship`, `not_a_swap`, `not_linkable`, `not_linked`, `refused`, `same_module`, `unknown_module`

**Related names** [`list_module_links`](ship.md#command-list_module_links)

## Command unload_charge

`ship` scope · `act` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship), [`module_command(unload_charge)`](conditions.md#module-unload_charge)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |

**Reads for `module_id`** [`list_modules`](ship.md#command-list_modules)

**Return path** `issued`, `pending`, `module_id`, `rack_id`

**Return path** `issued`, `pending`, `module_id`

**Possible game errors** `empty`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `no_charges`, `unknown_module`

**Related names** [`load_turret_from_rack`](ship.md#command-load_turret_from_rack)

## Command use_item

`ship` scope · `value` effect · 10 s budget

**Declared conditions** [`SHIP`](conditions.md#ship)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `item_id` | `int` | Required | — |

**Reads for `item_id`** [`list_cargo`](cargo.md#command-list_cargo)

**Return path** `issued`, `pending`, `item_id`

**Possible game errors** `unknown_item`, `not_used`

**Related names** [`get_shell_status`](shell.md#command-get_shell_status)

## Event fuel_low

`observe` scope · `read` effect

Below 20% fuel, reminders can recur every 120 seconds. The watcher uses a 25% rearm threshold.

**Producer** The fuel watcher checks vitals at 5 s intervals. The reminder interval is 120 s.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `fuel` | `float` | Required | — |
| `fuel_capacity` | `float` | Required | — |

## Event module_empty

`observe` scope · `read` effect

The loaded count reached zero. Manual unloading can produce the same transition as depletion.

**Producer** The health watcher checks vitals and fitted modules at 0.5 s intervals.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `module_id` | `int` | Required | — |
| `charge_type_id` | `int` | Required | — |

## Event ship_lost

`observe` scope · `read` effect

The client reports loss once per ship. Discard previous ship-specific observations.

**Producer** The flight watcher samples ship, location and movement state at 0.25 s intervals.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `ship_item_id` | `int` | Required | — |
