# Read lookup map

Build 3862672 · Static · [Worked examples and limits](../docs/lookups.md)

105 reads. The levels count references in required argument notes. They do not predict successful calls. A dash means no recorded entry.

[Reverse index](consumers.md) · [Condition index](conditions.md)

## No required arguments

73 reads

| Read | Scope | Required arguments and related reads | Conditions | Possible errors |
|---|---|---|---|---|
| [`available_commands`](api.md#command-available_commands) | observe | — | — | — |
| [`find_services`](chain.md#command-find_services) | observe | — | `SPACE` | Shared helper · `chain_reply`, `no_chain_character`, `too_many_changes` |
| [`get_build_plan`](industry.md#command-get_build_plan) | observe | — | — | Shared helper · `no_ship` |
| [`get_cast_quote`](nav.md#command-get_cast_quote) | observe | — | `SPACE` | `no_casting_vector`, `no_deploy_kit`, `not_the_kit`<br>Shared helper · `bad_direction`, `bad_target`, `no_target`, `too_close` |
| [`get_cast_status`](nav.md#command-get_cast_status) | observe | — | `SPACE` | — |
| [`get_chain_account`](chain.md#command-get_chain_account) | observe | — | — | Shared helper · `chain_reply`, `too_many_changes` |
| [`get_character_sheet`](shell.md#command-get_character_sheet) | observe | — | — | `not_in_game` |
| [`get_collision_shapes`](nav.md#command-get_collision_shapes) | observe | — | `SPACE`, `UNDOCKED` | `unknown_object`, `no_ship`<br>Shared helper · `docked`, `too_soon` |
| [`get_dock_services`](cargo.md#command-get_dock_services) | observe | — | — | `not_docked` |
| [`get_dock_status`](nav.md#command-get_dock_status) | observe | — | `SPACE` | Shared helper · `no_ship` |
| [`get_fleet`](fleet.md#command-get_fleet) | observe | — | — | — |
| [`get_fleet_structure`](fleet.md#command-get_fleet_structure) | observe | — | `IN_FLEET` | Shared helper · `not_in_fleet` |
| [`get_flight_input`](nav.md#command-get_flight_input) | observe | — | `SHIP` | Shared helper · `no_ship`, `session_changing`, `system_loading` |
| [`get_guidance`](objectives.md#command-get_guidance) | observe | — | — | — |
| [`get_jump_drive_range`](nav.md#command-get_jump_drive_range) | observe | — | `SPACE` | Shared helper · `unknown_system` |
| [`get_keeper_message`](keeper.md#command-get_keeper_message) | observe | — | — | — |
| [`get_map_info`](nav.md#command-get_map_info) | observe | — | — | `unknown_system`, `no_info`<br>Shared helper · `ambiguous_system` |
| [`get_merge_preview`](nav.md#command-get_merge_preview) | observe | — | `SPACE` | Shared helper · `not_docked`, `not_docked_with`, `several_docked` |
| [`get_render_off`](api.md#command-get_render_off) | observe | — | — | — |
| [`get_respawn_state`](respawn.md#command-get_respawn_state) | observe | — | — | — |
| [`get_route`](nav.md#command-get_route) | observe | — | — | — |
| [`get_shell_status`](shell.md#command-get_shell_status) | observe | — | — | `not_in_game` |
| [`get_ship_state`](nav.md#command-get_ship_state) | observe | — | — | `no_character`, `navigation_unavailable` |
| [`get_ship_stats`](ship.md#command-get_ship_stats) | observe | — | `SHIP` | Shared helper · `ship_not_loaded` |
| [`get_system_map`](nav.md#command-get_system_map) | observe | — | — | `unknown_system` |
| [`get_temperature`](shell.md#command-get_temperature) | observe | — | `SHIP` | `no_ship` |
| [`get_tribe`](tribe.md#command-get_tribe) | observe | — | — | `not_in_game` |
| [`get_view`](api.md#command-get_view) | observe | — | — | — |
| [`get_vitals`](ship.md#command-get_vitals) | observe | — | `SHIP` | `no_ship`<br>Shared helper · `ship_not_loaded` |
| [`get_wallet`](wallet.md#command-get_wallet) | observe | — | — | — |
| [`get_wallet_overview`](wallet.md#command-get_wallet_overview) | observe | — | — | — |
| [`list_abilities`](ship.md#command-list_abilities) | observe | — | `SHIP` | — |
| [`list_beacons`](nav.md#command-list_beacons) | observe | — | `SPACE` | Shared helper · `no_ship` |
| [`list_build_options`](build.md#command-list_build_options) | observe | — | `SHIP` | `no_ship` |
| [`list_cargo`](cargo.md#command-list_cargo) | observe | — | `SHIP` | Shared helper · `no_ship` |
| [`list_cast_targets`](nav.md#command-list_cast_targets) | observe | — | `SPACE` | — |
| [`list_characters`](account.md#command-list_characters) | observe | — | — | Shared helper · `disconnected`, `not_logged_in` |
| [`list_collision_objects`](nav.md#command-list_collision_objects) | observe | — | `SPACE`, `UNDOCKED` | `no_ship`<br>Shared helper · `docked`, `too_soon` |
| [`list_contacts`](contacts.md#command-list_contacts) | observe | — | — | — |
| [`list_dock_hold`](cargo.md#command-list_dock_hold) | observe | — | `DOCK_HOLD` | Shared helper · `no_hold` |
| [`list_fleet_adverts`](fleet.md#command-list_fleet_adverts) | observe | — | — | — |
| [`list_fleet_broadcasts`](fleet.md#command-list_fleet_broadcasts) | observe | — | `IN_FLEET` | — |
| [`list_fleet_join_requests`](fleet.md#command-list_fleet_join_requests) | fleet | — | `IN_FLEET`, `FLEET_BOSS` | Shared helper · `not_in_fleet` |
| [`list_game_messages`](messages.md#command-list_game_messages) | observe | — | — | — |
| [`list_ghost_starts`](ghosts.md#command-list_ghost_starts) | observe | — | — | Shared helper · `disconnected`, `ghost_client`, `not_logged_in`, `refused` |
| [`list_industry`](industry.md#command-list_industry) | observe | — | `SHIP` | Shared helper · `no_ship` |
| [`list_keys`](api.md#command-list_keys) | observe | — | — | — |
| [`list_kill_reports`](combat.md#command-list_kill_reports) | observe | — | — | `unknown_kind` |
| [`list_known_systems`](nav.md#command-list_known_systems) | observe | — | — | `not_on_map` |
| [`list_landmarks`](nav.md#command-list_landmarks) | observe | — | `SYSTEM_LOADED` | `disconnected`<br>Shared helper · `system_loading` |
| [`list_markers`](objectives.md#command-list_markers) | observe | — | — | — |
| [`list_module_links`](ship.md#command-list_module_links) | observe | — | `SHIP` | `unknown_module`<br>Shared helper · `no_ship` |
| [`list_modules`](ship.md#command-list_modules) | observe | — | `SHIP` | — |
| [`list_my_structures`](build.md#command-list_my_structures) | observe | — | — | — |
| [`list_nearby`](nav.md#command-list_nearby) | observe | — | `SPACE` | `disconnected` |
| [`list_notifications`](messages.md#command-list_notifications) | observe | — | — | — |
| [`list_objectives`](objectives.md#command-list_objectives) | observe | — | — | — |
| [`list_overview`](nav.md#command-list_overview) | observe | — | `SPACE` | — |
| [`list_prompts`](prompts.md#command-list_prompts) | observe | — | — | — |
| [`list_sections`](ship.md#command-list_sections) | observe | — | — | `no_ship` |
| [`list_shares`](wallet.md#command-list_shares) | wallet | — | — | `unknown_view` |
| [`list_ships`](nav.md#command-list_ships) | observe | — | `SYSTEM_LOADED` | `disconnected`<br>Shared helper · `system_loading` |
| [`list_signatures`](scan.md#command-list_signatures) | observe | — | `SPACE` | Shared helper · `no_ship` |
| [`list_sites`](nav.md#command-list_sites) | observe | — | `SYSTEM_LOADED` | `disconnected`<br>Shared helper · `system_loading` |
| [`list_targets`](combat.md#command-list_targets) | observe | — | — | — |
| [`list_tribe_applications`](tribe.md#command-list_tribe_applications) | observe | — | — | Shared helper · `not_in_game` |
| [`list_tribe_members`](tribe.md#command-list_tribe_members) | observe | — | — | `npc_tribe`<br>Shared helper · `not_in_game` |
| [`list_tribe_pending_expulsions`](tribe.md#command-list_tribe_pending_expulsions) | observe | — | — | `npc_tribe`<br>Shared helper · `not_in_game` |
| [`list_tribe_titles`](tribe.md#command-list_tribe_titles) | observe | — | — | `npc_tribe`<br>Shared helper · `not_in_game` |
| [`list_visible_structures`](nav.md#command-list_visible_structures) | observe | — | `SPACE` | Shared helper · `no_ship` |
| [`list_wallet_transactions`](wallet.md#command-list_wallet_transactions) | observe | — | — | — |
| [`look_around`](nav.md#command-look_around) | observe | — | `SPACE`, `UNDOCKED` | `unknown_directions`, `no_ship`, `unknown_object`<br>Shared helper · `docked` |
| [`show_info`](ship.md#command-show_info) | observe | — | — | `one_target`, `not_yours`, `not_in_space`, `unknown_object`, `unknown_type`<br>Shared helper · `no_ship` |

## Lookup depth 1

29 reads

| Read | Scope | Required arguments and related reads | Conditions | Possible errors |
|---|---|---|---|---|
| [`audit_tribe_member`](tribe.md#command-audit_tribe_member) | observe | `character_id` ← [`list_tribe_members`](tribe.md#command-list_tribe_members) | — | `npc_tribe`<br>Shared helper · `not_in_game` |
| [`check_placement`](build.md#command-check_placement) | observe | `type_id` ← [`list_build_options`](build.md#command-list_build_options) | `SPACE`, `UNDOCKED`, `NOT_WARPING` | Shared helper · `docked`, `no_ship`, `not_buildable`, `too_far`, `unknown_type` |
| [`get_beam_end`](combat.md#command-get_beam_end) | observe | `module_id` ← [`list_modules`](ship.md#command-list_modules) | `SHIP` | `unknown_module` |
| [`get_beam_state`](mining.md#command-get_beam_state) | observe | `module_id` ← [`list_modules`](ship.md#command-list_modules) | `SHIP` | Shared helper · `not_a_beam`, `unknown_module` |
| [`get_berth`](nav.md#command-get_berth) | observe | `ball_id` ← [`list_nearby`](nav.md#command-list_nearby) | `SPACE` | Shared helper · `not_a_refuge` |
| [`get_deposit`](build.md#command-get_deposit) | observe | `ball_id` ← [`list_landmarks`](nav.md#command-list_landmarks) or [`list_nearby`](nav.md#command-list_nearby) | `SPACE` | Shared helper · `no_deposit_window` |
| [`get_direction`](nav.md#command-get_direction) | observe | `ball_id` ← [`list_nearby`](nav.md#command-list_nearby) | `SPACE` | `no_ship`, `unknown_object` |
| [`get_gate`](build.md#command-get_gate) | observe | `ball_id` ← [`list_nearby`](nav.md#command-list_nearby) | `SPACE` | Shared helper · `not_a_gate` |
| [`get_node_fuel`](build.md#command-get_node_fuel) | observe | `item_id` ← [`list_my_structures`](build.md#command-list_my_structures) | — | `not_a_network_node`, `not_on_chain`, `no_reading`, `unknown_structure` |
| [`get_relay`](cargo.md#command-get_relay) | observe | `ball_id` ← [`list_nearby`](nav.md#command-list_nearby) | `SPACE`, `UNDOCKED` | Shared helper · `docked`, `no_ship`, `not_your_relay` |
| [`get_rock_analysis`](mining.md#command-get_rock_analysis) | observe | `ball_id` ← [`list_nearby`](nav.md#command-list_nearby) | `SPACE` | `not_a_rock`<br>Shared helper · `no_ship` |
| [`get_room_ammo`](ship.md#command-get_room_ammo) | observe | `module_id` ← [`list_modules`](ship.md#command-list_modules) | `SHIP` | Shared helper · `no_ammo_setting`, `unknown_module` |
| [`get_structure_chain`](chain.md#command-get_structure_chain) | observe | `ball_id` ← [`list_nearby`](nav.md#command-list_nearby) | `SPACE` | `unknown_object`<br>Shared helper · `chain_reply`, `no_chain_character`, `not_on_chain`, `too_many_changes` |
| [`get_structure_details`](build.md#command-get_structure_details) | observe | `item_id` ← [`list_my_structures`](build.md#command-list_my_structures) | — | `no_reading`<br>Shared helper · `unknown_structure` |
| [`get_trader`](cargo.md#command-get_trader) | observe | `ball_id` ← [`list_nearby`](nav.md#command-list_nearby) | `SPACE`, `UNDOCKED` | Shared helper · `docked`, `no_ship`, `not_a_trader`, `too_far` |
| [`get_transponder_mode`](ship.md#command-get_transponder_mode) | observe | `module_id` ← [`list_abilities`](ship.md#command-list_abilities) | `SHIP`, `TRANSPONDER` | `no_ability`<br>Shared helper · `unknown_module` |
| [`get_turret`](build.md#command-get_turret) | observe | `ball_id` ← [`list_nearby`](nav.md#command-list_nearby) | `SPACE` | Shared helper · `not_a_turret` |
| [`list_charges`](ship.md#command-list_charges) | observe | `module_id` ← [`list_modules`](ship.md#command-list_modules) | `SHIP`, `CHARGES` | Shared helper · `no_charges`, `unknown_module` |
| [`list_container`](cargo.md#command-list_container) | observe | `ball_id` ← [`list_nearby`](nav.md#command-list_nearby) | `SPACE`, `UNDOCKED`, `NOT_WARPING` | Shared helper · `not_lootable`, `too_far`, `unknown_object` |
| [`list_deliver_ports`](industry.md#command-list_deliver_ports) | observe | `module_id` ← [`list_industry`](industry.md#command-list_industry) | `SPACE` | Shared helper · `no_ship`, `not_a_builder`, `nothing_made` |
| [`list_dock_ports`](nav.md#command-list_dock_ports) | observe | `ball_id` ← [`list_nearby`](nav.md#command-list_nearby) | `SPACE`, `UNDOCKED` | `refused`<br>Shared helper · `docked`, `no_ship`, `too_far`, `unknown_object`, `unresolved` |
| [`list_exterior_spots`](ship.md#command-list_exterior_spots) | observe | `item_id` ← [`list_cargo`](cargo.md#command-list_cargo) | `SHIP` | `not_an_exterior_module`<br>Shared helper · `no_ship` |
| [`list_fit_spots`](ship.md#command-list_fit_spots) | observe | `item_id` ← [`list_cargo`](cargo.md#command-list_cargo) or [`list_modules`](ship.md#command-list_modules) | `SHIP` | `not_an_interior_module`<br>Shared helper · `no_ship` |
| [`list_fleet_moves`](fleet.md#command-list_fleet_moves) | observe | `character_id` ← [`get_fleet`](fleet.md#command-get_fleet) | `IN_FLEET` | `not_a_member` |
| [`list_hardpoints`](ship.md#command-list_hardpoints) | observe | `item_id` ← [`list_cargo`](cargo.md#command-list_cargo) | `HARDPOINTS` | `removed` |
| [`list_nest`](shell.md#command-list_nest) | observe | `module_id` ← [`list_modules`](ship.md#command-list_modules) | `SPACE` | Shared helper · `not_your_nest` |
| [`list_recipes`](industry.md#command-list_recipes) | observe | `module_id` ← [`list_industry`](industry.md#command-list_industry) | `SHIP`, `INDUSTRY` | `unknown_recipe`<br>Shared helper · `no_ship`, `unknown_module` |
| [`list_storage`](cargo.md#command-list_storage) | observe | `ball_id` ← [`list_nearby`](nav.md#command-list_nearby) | `SPACE`, `UNDOCKED` | Shared helper · `not_a_storage` |
| [`read_dapp_page`](chain.md#command-read_dapp_page) | observe | `ball_id` ← [`find_services`](chain.md#command-find_services) or [`list_nearby`](nav.md#command-list_nearby) | `SPACE` | `unknown_object`, `no_dapp_url`, `bad_url`<br>Shared helper · `chain_reply`, `no_chain_character`, `not_on_chain`, `too_many_changes` |

## Lookup depth 2

1 read

| Read | Scope | Required arguments and related reads | Conditions | Possible errors |
|---|---|---|---|---|
| [`preview_recipe`](industry.md#command-preview_recipe) | observe | `module_id` ← [`list_industry`](industry.md#command-list_industry)<br>`recipe_id` ← [`list_recipes`](industry.md#command-list_recipes) | `SHIP`, `module_command(preview_recipe)` | `no_run`<br>Shared helper · `missing_input`, `no_ship`, `not_an_input`, `offline`, `too_many_runs`, `unknown_module`, `unknown_recipe` |

## No complete lookup path

2 reads

| Read | Scope | Required arguments and related reads | Conditions | Possible errors |
|---|---|---|---|---|
| [`build_move_call`](chain.md#command-build_move_call) | observe | `target` ← unspecified | — | `bad_target`, `bad_argument`<br>Shared helper · `chain_reply`, `no_chain_character`, `too_many_changes` |
| [`find_character`](contacts.md#command-find_character) | observe | `name` ← unspecified | — | `name_too_short` |
