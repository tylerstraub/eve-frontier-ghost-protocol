# Which arguments mention this read?

Build 3847335 · Static · [Worked examples and limits](../docs/lookups.md)

251 mentions across 53 reads. These are documentation links. A mention can explain units or context. Check the result before reusing a value.

[Read lookup map](reads.md) · [Permissions](../docs/permissions.md)

| Referenced read | Distinct commands | Read | Act | Value |
|---|---:|---:|---:|---:|
| [`list_nearby`](#list_nearby) | 52 | 15 | 29 | 8 |
| [`list_modules`](#list_modules) | 32 | 8 | 23 | 1 |
| [`list_cargo`](#list_cargo) | 19 | 4 | 12 | 3 |
| [`list_industry`](#list_industry) | 12 | 3 | 7 | 2 |
| [`list_nest`](#list_nest) | 8 | 0 | 7 | 1 |
| [`get_fleet_structure`](#get_fleet_structure) | 7 | 0 | 7 | 0 |
| [`list_my_structures`](#list_my_structures) | 7 | 2 | 3 | 2 |
| [`get_fleet`](#get_fleet) | 5 | 1 | 4 | 0 |
| [`list_abilities`](#list_abilities) | 5 | 1 | 4 | 0 |
| [`get_build_plan`](#get_build_plan) | 4 | 0 | 4 | 0 |
| [`list_landmarks`](#list_landmarks) | 4 | 2 | 1 | 1 |
| [`list_cast_targets`](#list_cast_targets) | 3 | 1 | 2 | 0 |
| [`list_contacts`](#list_contacts) | 3 | 0 | 3 | 0 |
| [`list_recipes`](#list_recipes) | 3 | 1 | 1 | 1 |
| [`list_sections`](#list_sections) | 3 | 0 | 2 | 1 |
| [`list_tribe_members`](#list_tribe_members) | 3 | 1 | 2 | 0 |
| [`get_gate`](#get_gate) | 2 | 0 | 2 | 0 |
| [`get_ship_state`](#get_ship_state) | 2 | 1 | 1 | 0 |
| [`get_trader`](#get_trader) | 2 | 0 | 0 | 2 |
| [`list_build_options`](#list_build_options) | 2 | 1 | 0 | 1 |
| [`list_fit_spots`](#list_fit_spots) | 2 | 0 | 2 | 0 |
| [`list_known_systems`](#list_known_systems) | 2 | 1 | 1 | 0 |
| [`list_module_links`](#list_module_links) | 2 | 0 | 2 | 0 |
| [`list_overview`](#list_overview) | 2 | 1 | 1 | 0 |
| [`list_targets`](#list_targets) | 2 | 0 | 2 | 0 |
| [`list_visible_structures`](#list_visible_structures) | 2 | 0 | 2 | 0 |
| [`find_services`](#find_services) | 1 | 1 | 0 | 0 |
| [`get_character_sheet`](#get_character_sheet) | 1 | 0 | 0 | 1 |
| [`get_deposit`](#get_deposit) | 1 | 0 | 0 | 1 |
| [`get_dock_services`](#get_dock_services) | 1 | 0 | 1 | 0 |
| [`get_respawn_state`](#get_respawn_state) | 1 | 0 | 1 | 0 |
| [`get_room_ammo`](#get_room_ammo) | 1 | 0 | 1 | 0 |
| [`get_transponder_mode`](#get_transponder_mode) | 1 | 0 | 1 | 0 |
| [`get_tribe`](#get_tribe) | 1 | 0 | 1 | 0 |
| [`list_beacons`](#list_beacons) | 1 | 0 | 1 | 0 |
| [`list_characters`](#list_characters) | 1 | 0 | 1 | 0 |
| [`list_charges`](#list_charges) | 1 | 0 | 1 | 0 |
| [`list_collision_objects`](#list_collision_objects) | 1 | 1 | 0 | 0 |
| [`list_container`](#list_container) | 1 | 0 | 1 | 0 |
| [`list_deliver_ports`](#list_deliver_ports) | 1 | 0 | 1 | 0 |
| [`list_dock_hold`](#list_dock_hold) | 1 | 0 | 1 | 0 |
| [`list_dock_ports`](#list_dock_ports) | 1 | 0 | 1 | 0 |
| [`list_exterior_spots`](#list_exterior_spots) | 1 | 0 | 1 | 0 |
| [`list_fleet_adverts`](#list_fleet_adverts) | 1 | 0 | 1 | 0 |
| [`list_fleet_join_requests`](#list_fleet_join_requests) | 1 | 0 | 1 | 0 |
| [`list_fleet_moves`](#list_fleet_moves) | 1 | 0 | 1 | 0 |
| [`list_ghost_starts`](#list_ghost_starts) | 1 | 0 | 1 | 0 |
| [`list_keys`](#list_keys) | 1 | 0 | 1 | 0 |
| [`list_objectives`](#list_objectives) | 1 | 0 | 1 | 0 |
| [`list_prompts`](#list_prompts) | 1 | 0 | 1 | 0 |
| [`list_storage`](#list_storage) | 1 | 0 | 1 | 0 |
| [`list_tribe_applications`](#list_tribe_applications) | 1 | 0 | 1 | 0 |
| [`list_tribe_titles`](#list_tribe_titles) | 1 | 0 | 1 | 0 |

## list_nearby

See [`list_nearby`](nav.md#command-list_nearby) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`activate_trade_protocol`](cargo.md#command-activate_trade_protocol) | value | cargo | `ball_id` | — |
| [`approach`](nav.md#command-approach) | act | nav | `ball_id` | — |
| [`berth`](nav.md#command-berth) | act | nav | `ball_id` | — |
| [`board_berthed_ship`](nav.md#command-board_berthed_ship) | act | nav | `ball_id` | — |
| [`board_ship`](nav.md#command-board_ship) | act | ship | `ball_id` | — |
| [`buy_from_trader`](cargo.md#command-buy_from_trader) | value | wallet | `ball_id` | — |
| [`buy_lenses`](cargo.md#command-buy_lenses) | value | wallet | `ball_id` | — |
| [`cancel_construction`](build.md#command-cancel_construction) | value | build | `ball_id` | — |
| [`deposit_items`](build.md#command-deposit_items) | value | build | `ball_id` | — |
| [`dismantle_structure`](build.md#command-dismantle_structure) | value | build | `ball_id` | — |
| [`dock`](nav.md#command-dock) | act | nav | `ball_id` | — |
| [`eject_berthed_ship`](nav.md#command-eject_berthed_ship) | act | nav | `ball_id` | — |
| [`fly_to`](nav.md#command-fly_to) | act | nav | — | `ball_id` |
| [`get_berth`](nav.md#command-get_berth) | read | observe | `ball_id` | — |
| [`get_deposit`](build.md#command-get_deposit) | read | observe | `ball_id` | — |
| [`get_direction`](nav.md#command-get_direction) | read | observe | `ball_id` | — |
| [`get_gate`](build.md#command-get_gate) | read | observe | `ball_id` | — |
| [`get_relay`](cargo.md#command-get_relay) | read | observe | `ball_id` | — |
| [`get_rock_analysis`](mining.md#command-get_rock_analysis) | read | observe | `ball_id` | — |
| [`get_structure_chain`](chain.md#command-get_structure_chain) | read | observe | `ball_id` | — |
| [`get_trader`](cargo.md#command-get_trader) | read | observe | `ball_id` | — |
| [`get_turret`](build.md#command-get_turret) | read | observe | `ball_id` | — |
| [`initiate_static_cast`](nav.md#command-initiate_static_cast) | act | nav | `ball_id` | — |
| [`jump`](nav.md#command-jump) | act | nav | `ball_id` | — |
| [`jump_gate`](nav.md#command-jump_gate) | act | nav | `ball_id` | — |
| [`launch_berthed_ship`](nav.md#command-launch_berthed_ship) | act | nav | `ball_id` | — |
| [`link_gate`](build.md#command-link_gate) | act | wallet | `ball_id` | — |
| [`list_container`](cargo.md#command-list_container) | read | observe | `ball_id` | — |
| [`list_dock_ports`](nav.md#command-list_dock_ports) | read | observe | `ball_id` | — |
| [`list_storage`](cargo.md#command-list_storage) | read | observe | `ball_id` | — |
| [`load_turret`](build.md#command-load_turret) | act | build | `ball_id` | — |
| [`lock_target`](combat.md#command-lock_target) | act | combat | `ball_id` | — |
| [`look_around`](nav.md#command-look_around) | read | observe | — | `ball_id` |
| [`loot`](cargo.md#command-loot) | act | cargo | `ball_id` | — |
| [`publish_location`](build.md#command-publish_location) | act | build | `ball_id` | — |
| [`put_in_storage`](cargo.md#command-put_in_storage) | act | cargo | `ball_id` | — |
| [`read_dapp_page`](chain.md#command-read_dapp_page) | read | observe | `ball_id` | — |
| [`rename_structure`](build.md#command-rename_structure) | act | build | `ball_id` | — |
| [`sell_feral_data`](cargo.md#command-sell_feral_data) | value | cargo | `ball_id` | — |
| [`sell_to_trader`](cargo.md#command-sell_to_trader) | value | cargo | `ball_id` | — |
| [`set_gate_destination`](build.md#command-set_gate_destination) | act | build | `ball_id` | — |
| [`show_info`](ship.md#command-show_info) | read | observe | — | `ball_id`, `storage_id` |
| [`stack_all`](cargo.md#command-stack_all) | act | cargo | — | `ball_id` |
| [`start_mining`](mining.md#command-start_mining) | act | industry | `ball_id` | — |
| [`tag_target`](fleet.md#command-tag_target) | act | fleet | `ball_id` | — |
| [`take`](cargo.md#command-take) | act | cargo | `ball_id` | — |
| [`take_from_container`](cargo.md#command-take_from_container) | act | cargo | `ball_id` | — |
| [`take_from_storage`](cargo.md#command-take_from_storage) | act | cargo | `ball_id` | — |
| [`unlink_gate`](build.md#command-unlink_gate) | act | wallet | `ball_id` | — |
| [`warp_fleet_to`](fleet.md#command-warp_fleet_to) | act | fleet | `ball_id` | — |
| [`warp_to`](nav.md#command-warp_to) | act | nav | `ball_id` | — |
| [`warp_to_structure`](nav.md#command-warp_to_structure) | act | nav | — | `ball_id` |

## list_modules

See [`list_modules`](ship.md#command-list_modules) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`activate_module`](combat.md#command-activate_module) | act | ship | `module_id` | — |
| [`activate_shell`](shell.md#command-activate_shell) | act | character | `module_id` | — |
| [`awaken_shell`](shell.md#command-awaken_shell) | act | character | `module_id` | — |
| [`clear_spent_charges`](ship.md#command-clear_spent_charges) | act | ship | `module_id` | — |
| [`crown_shell`](shell.md#command-crown_shell) | act | character | `module_id` | — |
| [`deactivate_module`](combat.md#command-deactivate_module) | act | ship | `module_id` | — |
| [`directional_scan`](scan.md#command-directional_scan) | act | ship | `module_id` | — |
| [`get_beam_end`](combat.md#command-get_beam_end) | read | observe | `module_id` | — |
| [`get_beam_state`](mining.md#command-get_beam_state) | read | observe | `module_id` | — |
| [`get_room_ammo`](ship.md#command-get_room_ammo) | read | observe | `module_id` | — |
| [`link_modules`](ship.md#command-link_modules) | act | ship | `source_id` | — |
| [`list_charges`](ship.md#command-list_charges) | read | observe | `module_id` | — |
| [`list_fit_spots`](ship.md#command-list_fit_spots) | read | observe | `item_id` | — |
| [`list_module_links`](ship.md#command-list_module_links) | read | observe | — | `source_id` |
| [`list_nest`](shell.md#command-list_nest) | read | observe | `module_id` | — |
| [`load_charge`](ship.md#command-load_charge) | act | ship | `module_id` | — |
| [`load_turret_from_rack`](ship.md#command-load_turret_from_rack) | act | ship | `module_id` | — |
| [`move_module`](ship.md#command-move_module) | act | ship | `module_id` | — |
| [`rename_shell`](shell.md#command-rename_shell) | act | character | `module_id` | — |
| [`sedate_shell`](shell.md#command-sedate_shell) | act | character | `module_id` | — |
| [`set_module_online`](ship.md#command-set_module_online) | act | ship | `module_id` | — |
| [`set_room_ammo`](ship.md#command-set_room_ammo) | act | ship | `module_id` | — |
| [`show_info`](ship.md#command-show_info) | read | observe | — | `item_id` |
| [`start_mining`](mining.md#command-start_mining) | act | industry | `module_id` | — |
| [`stop_mining`](mining.md#command-stop_mining) | act | industry | `module_id` | — |
| [`store_shell_in_nest`](shell.md#command-store_shell_in_nest) | act | cargo | `module_id` | — |
| [`swap_worn_charges`](ship.md#command-swap_worn_charges) | act | ship | `module_id` | — |
| [`take_shell_from_nest`](shell.md#command-take_shell_from_nest) | act | cargo | `module_id` | — |
| [`uncrown_shell`](shell.md#command-uncrown_shell) | value | character | `module_id` | — |
| [`uninstall_module`](ship.md#command-uninstall_module) | act | ship | `module_id` | — |
| [`unlink_modules`](ship.md#command-unlink_modules) | act | ship | `source_id` | — |
| [`unload_charge`](ship.md#command-unload_charge) | act | ship | `module_id` | — |

## list_cargo

See [`list_cargo`](cargo.md#command-list_cargo) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`crown_shell`](shell.md#command-crown_shell) | act | character | `crown_id` | — |
| [`deposit_fuel`](build.md#command-deposit_fuel) | value | wallet | `fuel_item_id` | — |
| [`fit_crown`](shell.md#command-fit_crown) | act | character | `item_id` | — |
| [`fit_raiment`](shell.md#command-fit_raiment) | act | character | `item_id` | — |
| [`install_exterior_module`](ship.md#command-install_exterior_module) | act | ship | `item_id` | — |
| [`install_module`](ship.md#command-install_module) | act | ship | `item_id` | — |
| [`jettison`](cargo.md#command-jettison) | value | cargo | — | `item_id`, `item_ids` |
| [`launch_item`](cargo.md#command-launch_item) | act | build | `item_id` | — |
| [`list_exterior_spots`](ship.md#command-list_exterior_spots) | read | observe | `item_id` | — |
| [`list_fit_spots`](ship.md#command-list_fit_spots) | read | observe | `item_id` | — |
| [`list_hardpoints`](ship.md#command-list_hardpoints) | read | observe | `item_id` | — |
| [`load_turret`](build.md#command-load_turret) | act | build | `item_id` | — |
| [`move_to_container`](cargo.md#command-move_to_container) | act | cargo | `item_id`, `container_id` | — |
| [`put_in_storage`](cargo.md#command-put_in_storage) | act | cargo | `item_id` | — |
| [`refuel`](ship.md#command-refuel) | act | ship | — | `item_id`, `type_id` |
| [`show_info`](ship.md#command-show_info) | read | observe | — | `item_id` |
| [`split_stack`](cargo.md#command-split_stack) | act | cargo | `item_id` | — |
| [`store_shell_in_nest`](shell.md#command-store_shell_in_nest) | act | cargo | `item_id` | — |
| [`use_item`](ship.md#command-use_item) | value | ship | `item_id` | — |

## list_industry

See [`list_industry`](industry.md#command-list_industry) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`collect_output`](industry.md#command-collect_output) | act | industry | `module_id` | — |
| [`deliver_section`](industry.md#command-deliver_section) | act | ship | `module_id` | — |
| [`jettison_industry_items`](industry.md#command-jettison_industry_items) | value | industry | `module_id` | — |
| [`jettison_section`](industry.md#command-jettison_section) | act | ship | `module_id` | — |
| [`list_deliver_ports`](industry.md#command-list_deliver_ports) | read | observe | `module_id` | — |
| [`list_recipes`](industry.md#command-list_recipes) | read | observe | `module_id` | — |
| [`pause_job`](industry.md#command-pause_job) | act | industry | `module_id` | — |
| [`preview_recipe`](industry.md#command-preview_recipe) | read | observe | `module_id` | — |
| [`resume_job`](industry.md#command-resume_job) | act | industry | `module_id` | — |
| [`select_industry_module`](industry.md#command-select_industry_module) | act | industry | `module_id` | — |
| [`start_job`](industry.md#command-start_job) | value | industry | `module_id` | — |
| [`stop_job`](industry.md#command-stop_job) | act | industry | `module_id` | — |

## list_nest

See [`list_nest`](shell.md#command-list_nest) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`activate_shell`](shell.md#command-activate_shell) | act | character | `item_id` | — |
| [`awaken_shell`](shell.md#command-awaken_shell) | act | character | `item_id` | — |
| [`crown_shell`](shell.md#command-crown_shell) | act | character | `item_id` | — |
| [`rename_shell`](shell.md#command-rename_shell) | act | character | `item_id` | — |
| [`sedate_shell`](shell.md#command-sedate_shell) | act | character | `item_id` | — |
| [`store_shell_in_nest`](shell.md#command-store_shell_in_nest) | act | cargo | `item_id` | — |
| [`take_shell_from_nest`](shell.md#command-take_shell_from_nest) | act | cargo | `item_id` | — |
| [`uncrown_shell`](shell.md#command-uncrown_shell) | value | character | `item_id` | — |

## get_fleet_structure

See [`get_fleet_structure`](fleet.md#command-get_fleet_structure) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`create_squad`](fleet.md#command-create_squad) | act | fleet | `wing_id` | — |
| [`delete_squad`](fleet.md#command-delete_squad) | act | fleet | `squad_id` | — |
| [`delete_wing`](fleet.md#command-delete_wing) | act | fleet | `wing_id` | — |
| [`rename_squad`](fleet.md#command-rename_squad) | act | fleet | `squad_id` | — |
| [`rename_wing`](fleet.md#command-rename_wing) | act | fleet | `wing_id` | — |
| [`set_auto_join_squad`](fleet.md#command-set_auto_join_squad) | act | fleet | `squad_id` | — |
| [`watch_squad`](fleet.md#command-watch_squad) | act | fleet | `squad_id` | — |

## list_my_structures

See [`list_my_structures`](build.md#command-list_my_structures) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`deposit_fuel`](build.md#command-deposit_fuel) | value | wallet | `item_id` | — |
| [`edit_structure_details`](build.md#command-edit_structure_details) | act | wallet | `item_id` | — |
| [`get_node_fuel`](build.md#command-get_node_fuel) | read | observe | `item_id` | — |
| [`get_structure_details`](build.md#command-get_structure_details) | read | observe | `item_id` | — |
| [`set_structure_extension`](chain.md#command-set_structure_extension) | value | wallet | `item_id` | — |
| [`set_structure_online`](build.md#command-set_structure_online) | act | wallet | `item_id` | — |
| [`warp_to_structure`](nav.md#command-warp_to_structure) | act | nav | — | `item_id` |

## get_fleet

See [`get_fleet`](fleet.md#command-get_fleet) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`kick_fleet_member`](fleet.md#command-kick_fleet_member) | act | fleet | `character_id` | — |
| [`list_fleet_moves`](fleet.md#command-list_fleet_moves) | read | observe | `character_id` | — |
| [`make_fleet_leader`](fleet.md#command-make_fleet_leader) | act | fleet | `character_id` | — |
| [`move_fleet_member`](fleet.md#command-move_fleet_member) | act | fleet | `character_id` | — |
| [`warp_to_member`](fleet.md#command-warp_to_member) | act | fleet | `character_id` | — |

## list_abilities

See [`list_abilities`](ship.md#command-list_abilities) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`deploy`](ship.md#command-deploy) | act | ship | `module_id` | — |
| [`fire_weapon`](combat.md#command-fire_weapon) | act | combat | `module_id` | — |
| [`get_transponder_mode`](ship.md#command-get_transponder_mode) | read | observe | `module_id` | — |
| [`ready_module`](combat.md#command-ready_module) | act | ship | `module_id` | — |
| [`set_transponder_mode`](ship.md#command-set_transponder_mode) | act | ship | `module_id` | — |

## get_build_plan

See [`get_build_plan`](industry.md#command-get_build_plan) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`assign_builder`](industry.md#command-assign_builder) | act | industry | `module_id` | — |
| [`construct_planned_section`](industry.md#command-construct_planned_section) | act | industry | `entry_id`, `module_id` | — |
| [`plan_section`](industry.md#command-plan_section) | act | industry | — | `entry_id` |
| [`remove_planned_section`](industry.md#command-remove_planned_section) | act | industry | `entry_id` | — |

## list_landmarks

See [`list_landmarks`](nav.md#command-list_landmarks) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`deposit_items`](build.md#command-deposit_items) | value | build | `ball_id` | — |
| [`get_deposit`](build.md#command-get_deposit) | read | observe | `ball_id` | — |
| [`get_system_map`](nav.md#command-get_system_map) | read | observe | — | `solar_system_id` |
| [`warp_fleet_to`](fleet.md#command-warp_fleet_to) | act | fleet | `ball_id` | — |

## list_cast_targets

See [`list_cast_targets`](nav.md#command-list_cast_targets) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`cast_plot`](nav.md#command-cast_plot) | act | nav | — | `target_id` |
| [`get_cast_quote`](nav.md#command-get_cast_quote) | read | observe | — | `target_id` |
| [`launch_item`](cargo.md#command-launch_item) | act | build | — | `target_id` |

## list_contacts

See [`list_contacts`](contacts.md#command-list_contacts) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`edit_contact`](contacts.md#command-edit_contact) | act | social | `character_id` | — |
| [`manage_contact_labels`](contacts.md#command-manage_contact_labels) | act | social | — | `label_id` |
| [`remove_contact`](contacts.md#command-remove_contact) | act | social | `character_id` | — |

## list_recipes

See [`list_recipes`](industry.md#command-list_recipes) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`plan_section`](industry.md#command-plan_section) | act | industry | `type_id` | — |
| [`preview_recipe`](industry.md#command-preview_recipe) | read | observe | `recipe_id` | `item_ids` |
| [`start_job`](industry.md#command-start_job) | value | industry | `recipe_id` | `item_ids` |

## list_sections

See [`list_sections`](ship.md#command-list_sections) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`detach_section`](ship.md#command-detach_section) | value | ship | `section_id`, `connector_id` | — |
| [`plan_section`](industry.md#command-plan_section) | act | industry | — | `section_id` |
| [`set_root_section`](ship.md#command-set_root_section) | act | ship | `section_id` | — |

## list_tribe_members

See [`list_tribe_members`](tribe.md#command-list_tribe_members) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`audit_tribe_member`](tribe.md#command-audit_tribe_member) | read | observe | `character_id` | — |
| [`expel_tribe_member`](tribe.md#command-expel_tribe_member) | act | social | `character_id` | — |
| [`set_tribe_member`](tribe.md#command-set_tribe_member) | act | social | `character_id` | — |

## get_gate

See [`get_gate`](build.md#command-get_gate) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`link_gate`](build.md#command-link_gate) | act | wallet | `gate_id` | — |
| [`set_gate_destination`](build.md#command-set_gate_destination) | act | build | `solar_system_id` | — |

## get_ship_state

See [`get_ship_state`](nav.md#command-get_ship_state) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`cast_plot`](nav.md#command-cast_plot) | act | nav | — | `x` |
| [`get_cast_quote`](nav.md#command-get_cast_quote) | read | observe | — | `x` |

## get_trader

See [`get_trader`](cargo.md#command-get_trader) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`buy_from_trader`](cargo.md#command-buy_from_trader) | value | wallet | `item_id` | — |
| [`sell_to_trader`](cargo.md#command-sell_to_trader) | value | cargo | `type_id` | — |

## list_build_options

See [`list_build_options`](build.md#command-list_build_options) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`build_structure`](build.md#command-build_structure) | value | build | `type_id` | — |
| [`check_placement`](build.md#command-check_placement) | read | observe | `type_id` | — |

## list_fit_spots

See [`list_fit_spots`](ship.md#command-list_fit_spots) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`install_module`](ship.md#command-install_module) | act | ship | `section_id`, `x`, `y` | `rotation`, `level`, `tip_x`, `tip_y` |
| [`move_module`](ship.md#command-move_module) | act | ship | `section_id`, `x`, `y` | `rotation`, `level`, `tip_x`, `tip_y` |

## list_known_systems

See [`list_known_systems`](nav.md#command-list_known_systems) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`get_jump_drive_range`](nav.md#command-get_jump_drive_range) | read | observe | — | `solar_system_id` |
| [`jump_drive`](nav.md#command-jump_drive) | act | nav | `solar_system_id` | — |

## list_module_links

See [`list_module_links`](ship.md#command-list_module_links) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`link_modules`](ship.md#command-link_modules) | act | ship | `target_id` | — |
| [`unlink_modules`](ship.md#command-unlink_modules) | act | ship | `target_id` | — |

## list_overview

See [`list_overview`](nav.md#command-list_overview) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`fly_to`](nav.md#command-fly_to) | act | nav | — | `ball_id` |
| [`show_info`](ship.md#command-show_info) | read | observe | — | `ball_id` |

## list_targets

See [`list_targets`](combat.md#command-list_targets) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`cancel_lock`](combat.md#command-cancel_lock) | act | combat | `ball_id` | — |
| [`select_target`](combat.md#command-select_target) | act | combat | `ball_id` | — |

## list_visible_structures

See [`list_visible_structures`](nav.md#command-list_visible_structures) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`set_structure_transponder`](build.md#command-set_structure_transponder) | act | build | `item_id` | — |
| [`warp_to_structure`](nav.md#command-warp_to_structure) | act | nav | — | `item_id` |

## find_services

See [`find_services`](chain.md#command-find_services) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`read_dapp_page`](chain.md#command-read_dapp_page) | read | observe | `ball_id` | — |

## get_character_sheet

See [`get_character_sheet`](shell.md#command-get_character_sheet) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`delete_memory`](shell.md#command-delete_memory) | value | character | `memory_id` | — |

## get_deposit

See [`get_deposit`](build.md#command-get_deposit) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`deposit_items`](build.md#command-deposit_items) | value | build | `type_id` | `inventory_id` |

## get_dock_services

See [`get_dock_services`](cargo.md#command-get_dock_services) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`refuel_at_dock`](cargo.md#command-refuel_at_dock) | act | ship | — | `type_id` |

## get_respawn_state

See [`get_respawn_state`](respawn.md#command-get_respawn_state) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`respawn_at`](respawn.md#command-respawn_at) | act | character | `solar_system_id` | `spawn_index`, `method_index` |

## get_room_ammo

See [`get_room_ammo`](ship.md#command-get_room_ammo) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`set_room_ammo`](ship.md#command-set_room_ammo) | act | ship | `type_id` | — |

## get_transponder_mode

See [`get_transponder_mode`](ship.md#command-get_transponder_mode) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`set_transponder_mode`](ship.md#command-set_transponder_mode) | act | ship | `channel` | — |

## get_tribe

See [`get_tribe`](tribe.md#command-get_tribe) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`apply_to_tribe`](tribe.md#command-apply_to_tribe) | act | social | `tribe_id` | — |

## list_beacons

See [`list_beacons`](nav.md#command-list_beacons) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`warp_to_beacon`](nav.md#command-warp_to_beacon) | act | nav | `beacon_id` | — |

## list_characters

See [`list_characters`](account.md#command-list_characters) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`enter_game`](account.md#command-enter_game) | act | character | `character_id` | — |

## list_charges

See [`list_charges`](ship.md#command-list_charges) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`load_charge`](ship.md#command-load_charge) | act | ship | `type_id` | — |

## list_collision_objects

See [`list_collision_objects`](nav.md#command-list_collision_objects) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`get_collision_shapes`](nav.md#command-get_collision_shapes) | read | observe | — | `ball_id` |

## list_container

See [`list_container`](cargo.md#command-list_container) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`take_from_container`](cargo.md#command-take_from_container) | act | cargo | `item_id` | — |

## list_deliver_ports

See [`list_deliver_ports`](industry.md#command-list_deliver_ports) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`deliver_section`](industry.md#command-deliver_section) | act | ship | `port` | `item_connector`, `rotation` |

## list_dock_hold

See [`list_dock_hold`](cargo.md#command-list_dock_hold) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`take_from_dock`](cargo.md#command-take_from_dock) | act | cargo | — | `item_id` |

## list_dock_ports

See [`list_dock_ports`](nav.md#command-list_dock_ports) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`dock`](nav.md#command-dock) | act | nav | — | `ship_port`, `target_port` |

## list_exterior_spots

See [`list_exterior_spots`](ship.md#command-list_exterior_spots) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`install_exterior_module`](ship.md#command-install_exterior_module) | act | ship | `section_id`, `x`, `y`, `level`, `facing` | `quarter_turns` |

## list_fleet_adverts

See [`list_fleet_adverts`](fleet.md#command-list_fleet_adverts) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`apply_to_fleet`](fleet.md#command-apply_to_fleet) | act | fleet | `fleet_id` | — |

## list_fleet_join_requests

See [`list_fleet_join_requests`](fleet.md#command-list_fleet_join_requests) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`answer_fleet_join_request`](fleet.md#command-answer_fleet_join_request) | act | fleet | `character_id` | — |

## list_fleet_moves

See [`list_fleet_moves`](fleet.md#command-list_fleet_moves) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`move_fleet_member`](fleet.md#command-move_fleet_member) | act | fleet | — | `wing_id`, `squad_id` |

## list_ghost_starts

See [`list_ghost_starts`](ghosts.md#command-list_ghost_starts) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`create_ghost`](ghosts.md#command-create_ghost) | act | character | `start_mode` | `group_id` |

## list_keys

See [`list_keys`](api.md#command-list_keys) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`press_key`](api.md#command-press_key) | act | ui | `name` | — |

## list_objectives

See [`list_objectives`](objectives.md#command-list_objectives) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`skip_objective`](objectives.md#command-skip_objective) | act | observe | `key` | — |

## list_prompts

See [`list_prompts`](prompts.md#command-list_prompts) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`answer_prompt`](prompts.md#command-answer_prompt) | act | observe | `prompt_id`, `option` | — |

## list_storage

See [`list_storage`](cargo.md#command-list_storage) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`take_from_storage`](cargo.md#command-take_from_storage) | act | cargo | — | `item_id` |

## list_tribe_applications

See [`list_tribe_applications`](tribe.md#command-list_tribe_applications) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`answer_tribe_application`](tribe.md#command-answer_tribe_application) | act | social | `application_id` | — |

## list_tribe_titles

See [`list_tribe_titles`](tribe.md#command-list_tribe_titles) for the source read.

| Command | Effect | Scope | Required fields mentioning it | Optional fields mentioning it |
|---|---|---|---|---|
| [`edit_tribe_title`](tribe.md#command-edit_tribe_title) | act | social | `title_id` | — |
