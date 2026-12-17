# Command and event directory

Build 3862672 · Static declarations · [How to read the tables](../docs/catalog.md)

[Event checks](reconciliation.md) · [Read lookup map](reads.md) · [Reverse index](consumers.md) · [Condition index](conditions.md) · [Argument notes](../docs/availability.md)

Find a name on this page, then follow its link for fields and limits. The same name can be both a command and an event.

| Group | Commands | Events |
|---|---:|---:|
| [account](account.md) | 2 | 0 |
| [api](api.md) | 9 | 0 |
| [build](build.md) | 22 | 0 |
| [cargo](cargo.md) | 25 | 0 |
| [chain](chain.md) | 7 | 0 |
| [chat](chat.md) | 0 | 1 |
| [combat](combat.md) | 13 | 7 |
| [contacts](contacts.md) | 8 | 0 |
| [dapp](dapp.md) | 3 | 0 |
| [fleet](fleet.md) | 32 | 8 |
| [ghosts](ghosts.md) | 2 | 0 |
| [industry](industry.md) | 18 | 1 |
| [keeper](keeper.md) | 2 | 1 |
| [messages](messages.md) | 2 | 3 |
| [mining](mining.md) | 5 | 2 |
| [nav](nav.md) | 55 | 10 |
| [objectives](objectives.md) | 6 | 0 |
| [player](player.md) | 2 | 0 |
| [prompts](prompts.md) | 2 | 1 |
| [respawn](respawn.md) | 3 | 2 |
| [scan](scan.md) | 2 | 1 |
| [shell](shell.md) | 19 | 4 |
| [ship](ship.md) | 36 | 3 |
| [tribe](tribe.md) | 15 | 0 |
| [wallet](wallet.md) | 7 | 0 |

## account

**Commands** [`enter_game`](account.md#command-enter_game) · [`list_characters`](account.md#command-list_characters)


## api

**Commands** [`available_commands`](api.md#command-available_commands) · [`clear_lines`](api.md#command-clear_lines) · [`draw_line`](api.md#command-draw_line) · [`get_render_off`](api.md#command-get_render_off) · [`get_view`](api.md#command-get_view) · [`list_keys`](api.md#command-list_keys) · [`open_view`](api.md#command-open_view) · [`press_key`](api.md#command-press_key) · [`set_render_off`](api.md#command-set_render_off)


## build

**Commands** [`build_structure`](build.md#command-build_structure) · [`cancel_construction`](build.md#command-cancel_construction) · [`check_placement`](build.md#command-check_placement) · [`deposit_fuel`](build.md#command-deposit_fuel) · [`deposit_items`](build.md#command-deposit_items) · [`dismantle_structure`](build.md#command-dismantle_structure) · [`edit_structure_details`](build.md#command-edit_structure_details) · [`get_deposit`](build.md#command-get_deposit) · [`get_gate`](build.md#command-get_gate) · [`get_node_fuel`](build.md#command-get_node_fuel) · [`get_structure_details`](build.md#command-get_structure_details) · [`get_turret`](build.md#command-get_turret) · [`link_gate`](build.md#command-link_gate) · [`list_build_options`](build.md#command-list_build_options) · [`list_my_structures`](build.md#command-list_my_structures) · [`load_turret`](build.md#command-load_turret) · [`publish_location`](build.md#command-publish_location) · [`rename_structure`](build.md#command-rename_structure) · [`set_gate_destination`](build.md#command-set_gate_destination) · [`set_structure_online`](build.md#command-set_structure_online) · [`set_structure_transponder`](build.md#command-set_structure_transponder) · [`unlink_gate`](build.md#command-unlink_gate)


## cargo

**Commands** [`activate_trade_protocol`](cargo.md#command-activate_trade_protocol) · [`buy_from_trader`](cargo.md#command-buy_from_trader) · [`buy_lenses`](cargo.md#command-buy_lenses) · [`get_dock_services`](cargo.md#command-get_dock_services) · [`get_relay`](cargo.md#command-get_relay) · [`get_trader`](cargo.md#command-get_trader) · [`jettison`](cargo.md#command-jettison) · [`launch_item`](cargo.md#command-launch_item) · [`list_cargo`](cargo.md#command-list_cargo) · [`list_container`](cargo.md#command-list_container) · [`list_dock_hold`](cargo.md#command-list_dock_hold) · [`list_storage`](cargo.md#command-list_storage) · [`loot`](cargo.md#command-loot) · [`move_to_container`](cargo.md#command-move_to_container) · [`put_in_storage`](cargo.md#command-put_in_storage) · [`refuel_at_dock`](cargo.md#command-refuel_at_dock) · [`repackage_item`](cargo.md#command-repackage_item) · [`sell_feral_data`](cargo.md#command-sell_feral_data) · [`sell_to_trader`](cargo.md#command-sell_to_trader) · [`split_stack`](cargo.md#command-split_stack) · [`stack_all`](cargo.md#command-stack_all) · [`take`](cargo.md#command-take) · [`take_from_container`](cargo.md#command-take_from_container) · [`take_from_dock`](cargo.md#command-take_from_dock) · [`take_from_storage`](cargo.md#command-take_from_storage)


## chain

**Commands** [`build_move_call`](chain.md#command-build_move_call) · [`find_services`](chain.md#command-find_services) · [`get_chain_account`](chain.md#command-get_chain_account) · [`get_structure_chain`](chain.md#command-get_structure_chain) · [`publish_move_package`](chain.md#command-publish_move_package) · [`read_dapp_page`](chain.md#command-read_dapp_page) · [`set_structure_extension`](chain.md#command-set_structure_extension)


## chat

**Events** [`chat_message`](chat.md#event-chat_message)


## combat

**Commands** [`activate_module`](combat.md#command-activate_module) · [`aim_weapon`](combat.md#command-aim_weapon) · [`cancel_lock`](combat.md#command-cancel_lock) · [`deactivate_module`](combat.md#command-deactivate_module) · [`fire_weapon`](combat.md#command-fire_weapon) · [`get_beam_end`](combat.md#command-get_beam_end) · [`list_kill_reports`](combat.md#command-list_kill_reports) · [`list_targets`](combat.md#command-list_targets) · [`lock_target`](combat.md#command-lock_target) · [`ready_module`](combat.md#command-ready_module) · [`select_target`](combat.md#command-select_target) · [`stop_weapon`](combat.md#command-stop_weapon) · [`unlock_target`](combat.md#command-unlock_target)

**Events** [`attacked_by`](combat.md#event-attacked_by) · [`hull_critical`](combat.md#event-hull_critical) · [`hull_low`](combat.md#event-hull_low) · [`lock_released`](combat.md#event-lock_released) · [`locked_by`](combat.md#event-locked_by) · [`target_locked`](combat.md#event-target_locked) · [`target_lost`](combat.md#event-target_lost)


## contacts

**Commands** [`add_contact`](contacts.md#command-add_contact) · [`block_contact`](contacts.md#command-block_contact) · [`edit_contact`](contacts.md#command-edit_contact) · [`find_character`](contacts.md#command-find_character) · [`list_contacts`](contacts.md#command-list_contacts) · [`manage_contact_labels`](contacts.md#command-manage_contact_labels) · [`remove_contact`](contacts.md#command-remove_contact) · [`set_tribe_contact`](contacts.md#command-set_tribe_contact)


## dapp

**Commands** [`preview_dapp_transaction`](dapp.md#command-preview_dapp_transaction) · [`sign_dapp_message`](dapp.md#command-sign_dapp_message) · [`sign_dapp_transaction`](dapp.md#command-sign_dapp_transaction)


## fleet

**Commands** [`advertise_fleet`](fleet.md#command-advertise_fleet) · [`answer_fleet_join_request`](fleet.md#command-answer_fleet_join_request) · [`apply_to_fleet`](fleet.md#command-apply_to_fleet) · [`clear_watchlist`](fleet.md#command-clear_watchlist) · [`create_fleet`](fleet.md#command-create_fleet) · [`create_squad`](fleet.md#command-create_squad) · [`create_wing`](fleet.md#command-create_wing) · [`delete_squad`](fleet.md#command-delete_squad) · [`delete_wing`](fleet.md#command-delete_wing) · [`fleet_broadcast`](fleet.md#command-fleet_broadcast) · [`get_fleet`](fleet.md#command-get_fleet) · [`get_fleet_structure`](fleet.md#command-get_fleet_structure) · [`invite_to_fleet`](fleet.md#command-invite_to_fleet) · [`kick_fleet_member`](fleet.md#command-kick_fleet_member) · [`leave_fleet`](fleet.md#command-leave_fleet) · [`list_fleet_adverts`](fleet.md#command-list_fleet_adverts) · [`list_fleet_broadcasts`](fleet.md#command-list_fleet_broadcasts) · [`list_fleet_join_requests`](fleet.md#command-list_fleet_join_requests) · [`list_fleet_moves`](fleet.md#command-list_fleet_moves) · [`make_fleet_leader`](fleet.md#command-make_fleet_leader) · [`move_fleet_member`](fleet.md#command-move_fleet_member) · [`regroup_fleet`](fleet.md#command-regroup_fleet) · [`remove_fleet_advert`](fleet.md#command-remove_fleet_advert) · [`rename_squad`](fleet.md#command-rename_squad) · [`rename_wing`](fleet.md#command-rename_wing) · [`respond_fleet_invite`](fleet.md#command-respond_fleet_invite) · [`set_auto_join_squad`](fleet.md#command-set_auto_join_squad) · [`set_takes_fleet_warp`](fleet.md#command-set_takes_fleet_warp) · [`tag_target`](fleet.md#command-tag_target) · [`warp_fleet_to`](fleet.md#command-warp_fleet_to) · [`warp_to_member`](fleet.md#command-warp_to_member) · [`watch_squad`](fleet.md#command-watch_squad)

**Events** [`fleet_broadcast`](fleet.md#event-fleet_broadcast) · [`fleet_invite`](fleet.md#event-fleet_invite) · [`fleet_invite_declined`](fleet.md#event-fleet_invite_declined) · [`fleet_joined`](fleet.md#event-fleet_joined) · [`fleet_left`](fleet.md#event-fleet_left) · [`fleet_member_changed`](fleet.md#event-fleet_member_changed) · [`fleet_member_joined`](fleet.md#event-fleet_member_joined) · [`fleet_member_left`](fleet.md#event-fleet_member_left)


## ghosts

**Commands** [`create_ghost`](ghosts.md#command-create_ghost) · [`list_ghost_starts`](ghosts.md#command-list_ghost_starts)


## industry

**Commands** [`assign_builder`](industry.md#command-assign_builder) · [`collect_output`](industry.md#command-collect_output) · [`construct_planned_section`](industry.md#command-construct_planned_section) · [`deliver_section`](industry.md#command-deliver_section) · [`get_build_plan`](industry.md#command-get_build_plan) · [`jettison_industry_items`](industry.md#command-jettison_industry_items) · [`jettison_section`](industry.md#command-jettison_section) · [`list_deliver_ports`](industry.md#command-list_deliver_ports) · [`list_industry`](industry.md#command-list_industry) · [`list_recipes`](industry.md#command-list_recipes) · [`pause_job`](industry.md#command-pause_job) · [`plan_section`](industry.md#command-plan_section) · [`preview_recipe`](industry.md#command-preview_recipe) · [`remove_planned_section`](industry.md#command-remove_planned_section) · [`resume_job`](industry.md#command-resume_job) · [`select_industry_module`](industry.md#command-select_industry_module) · [`start_job`](industry.md#command-start_job) · [`stop_job`](industry.md#command-stop_job)

**Events** [`industry_job_ready`](industry.md#event-industry_job_ready)


## keeper

**Commands** [`dismiss_keeper_message`](keeper.md#command-dismiss_keeper_message) · [`get_keeper_message`](keeper.md#command-get_keeper_message)

**Events** [`keeper_message`](keeper.md#event-keeper_message)


## messages

**Commands** [`list_game_messages`](messages.md#command-list_game_messages) · [`list_notifications`](messages.md#command-list_notifications)

**Events** [`game_message`](messages.md#event-game_message) · [`notification`](messages.md#event-notification) · [`server_shutdown`](messages.md#event-server_shutdown)


## mining

**Commands** [`aim_mining`](mining.md#command-aim_mining) · [`get_beam_state`](mining.md#command-get_beam_state) · [`get_rock_analysis`](mining.md#command-get_rock_analysis) · [`start_mining`](mining.md#command-start_mining) · [`stop_mining`](mining.md#command-stop_mining)

**Events** [`beam_failed`](mining.md#event-beam_failed) · [`beam_hit_changed`](mining.md#event-beam_hit_changed)


## nav

**Commands** [`add_waypoint`](nav.md#command-add_waypoint) · [`approach`](nav.md#command-approach) · [`berth`](nav.md#command-berth) · [`board_berthed_ship`](nav.md#command-board_berthed_ship) · [`board_ship`](nav.md#command-board_ship) · [`cancel_docking`](nav.md#command-cancel_docking) · [`cast_abort`](nav.md#command-cast_abort) · [`cast_commit`](nav.md#command-cast_commit) · [`cast_plot`](nav.md#command-cast_plot) · [`clear_route`](nav.md#command-clear_route) · [`dock`](nav.md#command-dock) · [`eject_berthed_ship`](nav.md#command-eject_berthed_ship) · [`fly_to`](nav.md#command-fly_to) · [`get_berth`](nav.md#command-get_berth) · [`get_cast_quote`](nav.md#command-get_cast_quote) · [`get_cast_status`](nav.md#command-get_cast_status) · [`get_collision_shapes`](nav.md#command-get_collision_shapes) · [`get_direction`](nav.md#command-get_direction) · [`get_dock_status`](nav.md#command-get_dock_status) · [`get_flight_input`](nav.md#command-get_flight_input) · [`get_jump_drive_range`](nav.md#command-get_jump_drive_range) · [`get_map_info`](nav.md#command-get_map_info) · [`get_merge_preview`](nav.md#command-get_merge_preview) · [`get_route`](nav.md#command-get_route) · [`get_ship_state`](nav.md#command-get_ship_state) · [`get_system_map`](nav.md#command-get_system_map) · [`initiate_static_cast`](nav.md#command-initiate_static_cast) · [`jump`](nav.md#command-jump) · [`jump_drive`](nav.md#command-jump_drive) · [`jump_gate`](nav.md#command-jump_gate) · [`launch_berthed_ship`](nav.md#command-launch_berthed_ship) · [`list_beacons`](nav.md#command-list_beacons) · [`list_cast_targets`](nav.md#command-list_cast_targets) · [`list_collision_objects`](nav.md#command-list_collision_objects) · [`list_dock_ports`](nav.md#command-list_dock_ports) · [`list_known_systems`](nav.md#command-list_known_systems) · [`list_landmarks`](nav.md#command-list_landmarks) · [`list_nearby`](nav.md#command-list_nearby) · [`list_overview`](nav.md#command-list_overview) · [`list_ships`](nav.md#command-list_ships) · [`list_sites`](nav.md#command-list_sites) · [`list_visible_structures`](nav.md#command-list_visible_structures) · [`look_around`](nav.md#command-look_around) · [`merge_section`](nav.md#command-merge_section) · [`remove_waypoint`](nav.md#command-remove_waypoint) · [`set_flight_input`](nav.md#command-set_flight_input) · [`set_flight_mode`](nav.md#command-set_flight_mode) · [`set_route`](nav.md#command-set_route) · [`set_throttle`](nav.md#command-set_throttle) · [`stop`](nav.md#command-stop) · [`undock`](nav.md#command-undock) · [`undock_berth`](nav.md#command-undock_berth) · [`warp_to`](nav.md#command-warp_to) · [`warp_to_beacon`](nav.md#command-warp_to_beacon) · [`warp_to_structure`](nav.md#command-warp_to_structure)

**Events** [`came_to_rest`](nav.md#event-came_to_rest) · [`cast_arrived`](nav.md#event-cast_arrived) · [`collision`](nav.md#event-collision) · [`dock_changed`](nav.md#event-dock_changed) · [`jumped`](nav.md#event-jumped) · [`object_added`](nav.md#event-object_added) · [`object_removed`](nav.md#event-object_removed) · [`speed_reached`](nav.md#event-speed_reached) · [`warp_finished`](nav.md#event-warp_finished) · [`warp_started`](nav.md#event-warp_started)


## objectives

**Commands** [`get_guidance`](objectives.md#command-get_guidance) · [`list_markers`](objectives.md#command-list_markers) · [`list_objectives`](objectives.md#command-list_objectives) · [`restart_tutorial`](objectives.md#command-restart_tutorial) · [`skip_objective`](objectives.md#command-skip_objective) · [`skip_tutorial`](objectives.md#command-skip_tutorial)


## player

**Commands** [`ask_player`](player.md#command-ask_player) · [`notify_player`](player.md#command-notify_player)


## prompts

**Commands** [`answer_prompt`](prompts.md#command-answer_prompt) · [`list_prompts`](prompts.md#command-list_prompts)

**Events** [`prompt_opened`](prompts.md#event-prompt_opened)


## respawn

**Commands** [`get_respawn_state`](respawn.md#command-get_respawn_state) · [`respawn_at`](respawn.md#command-respawn_at) · [`sever_connection`](respawn.md#command-sever_connection)

**Events** [`death_screen`](respawn.md#event-death_screen) · [`respawn_map`](respawn.md#event-respawn_map)


## scan

**Commands** [`directional_scan`](scan.md#command-directional_scan) · [`list_signatures`](scan.md#command-list_signatures)

**Events** [`scan_finished`](scan.md#event-scan_finished)


## shell

**Commands** [`activate_shell`](shell.md#command-activate_shell) · [`ascend`](shell.md#command-ascend) · [`awaken_shell`](shell.md#command-awaken_shell) · [`create_crown`](shell.md#command-create_crown) · [`crown_shell`](shell.md#command-crown_shell) · [`delete_crown`](shell.md#command-delete_crown) · [`delete_memory`](shell.md#command-delete_memory) · [`delete_raiment`](shell.md#command-delete_raiment) · [`fit_crown`](shell.md#command-fit_crown) · [`fit_raiment`](shell.md#command-fit_raiment) · [`get_character_sheet`](shell.md#command-get_character_sheet) · [`get_shell_status`](shell.md#command-get_shell_status) · [`get_temperature`](shell.md#command-get_temperature) · [`list_nest`](shell.md#command-list_nest) · [`rename_shell`](shell.md#command-rename_shell) · [`sedate_shell`](shell.md#command-sedate_shell) · [`store_shell_in_nest`](shell.md#command-store_shell_in_nest) · [`take_shell_from_nest`](shell.md#command-take_shell_from_nest) · [`uncrown_shell`](shell.md#command-uncrown_shell)

**Events** [`shell_injured`](shell.md#event-shell_injured) · [`status_effect_armed`](shell.md#event-status_effect_armed) · [`status_effect_disarmed`](shell.md#event-status_effect_disarmed) · [`status_effect_triggered`](shell.md#event-status_effect_triggered)


## ship

**Commands** [`abort_self_destruct`](ship.md#command-abort_self_destruct) · [`clear_spent_charges`](ship.md#command-clear_spent_charges) · [`deploy`](ship.md#command-deploy) · [`detach_section`](ship.md#command-detach_section) · [`get_room_ammo`](ship.md#command-get_room_ammo) · [`get_ship_stats`](ship.md#command-get_ship_stats) · [`get_transponder_mode`](ship.md#command-get_transponder_mode) · [`get_vitals`](ship.md#command-get_vitals) · [`install_exterior_module`](ship.md#command-install_exterior_module) · [`install_module`](ship.md#command-install_module) · [`link_modules`](ship.md#command-link_modules) · [`list_abilities`](ship.md#command-list_abilities) · [`list_charges`](ship.md#command-list_charges) · [`list_exterior_spots`](ship.md#command-list_exterior_spots) · [`list_fit_spots`](ship.md#command-list_fit_spots) · [`list_hardpoints`](ship.md#command-list_hardpoints) · [`list_module_links`](ship.md#command-list_module_links) · [`list_modules`](ship.md#command-list_modules) · [`list_sections`](ship.md#command-list_sections) · [`load_charge`](ship.md#command-load_charge) · [`load_turret_from_rack`](ship.md#command-load_turret_from_rack) · [`move_module`](ship.md#command-move_module) · [`refuel`](ship.md#command-refuel) · [`rename_ship`](ship.md#command-rename_ship) · [`self_destruct`](ship.md#command-self_destruct) · [`set_module_online`](ship.md#command-set_module_online) · [`set_room_ammo`](ship.md#command-set_room_ammo) · [`set_root_section`](ship.md#command-set_root_section) · [`set_ship_power`](ship.md#command-set_ship_power) · [`set_transponder_mode`](ship.md#command-set_transponder_mode) · [`show_info`](ship.md#command-show_info) · [`swap_worn_charges`](ship.md#command-swap_worn_charges) · [`uninstall_module`](ship.md#command-uninstall_module) · [`unlink_modules`](ship.md#command-unlink_modules) · [`unload_charge`](ship.md#command-unload_charge) · [`use_item`](ship.md#command-use_item)

**Events** [`fuel_low`](ship.md#event-fuel_low) · [`module_empty`](ship.md#event-module_empty) · [`ship_lost`](ship.md#event-ship_lost)


## tribe

**Commands** [`answer_tribe_application`](tribe.md#command-answer_tribe_application) · [`apply_to_tribe`](tribe.md#command-apply_to_tribe) · [`audit_tribe_member`](tribe.md#command-audit_tribe_member) · [`create_tribe`](tribe.md#command-create_tribe) · [`edit_tribe_details`](tribe.md#command-edit_tribe_details) · [`edit_tribe_title`](tribe.md#command-edit_tribe_title) · [`expel_tribe_member`](tribe.md#command-expel_tribe_member) · [`get_tribe`](tribe.md#command-get_tribe) · [`list_tribe_applications`](tribe.md#command-list_tribe_applications) · [`list_tribe_members`](tribe.md#command-list_tribe_members) · [`list_tribe_pending_expulsions`](tribe.md#command-list_tribe_pending_expulsions) · [`list_tribe_titles`](tribe.md#command-list_tribe_titles) · [`quit_tribe`](tribe.md#command-quit_tribe) · [`send_tribe_invitation`](tribe.md#command-send_tribe_invitation) · [`set_tribe_member`](tribe.md#command-set_tribe_member)


## wallet

**Commands** [`exchange_currency`](wallet.md#command-exchange_currency) · [`get_wallet`](wallet.md#command-get_wallet) · [`get_wallet_overview`](wallet.md#command-get_wallet_overview) · [`give_money`](wallet.md#command-give_money) · [`give_shares`](wallet.md#command-give_shares) · [`list_shares`](wallet.md#command-list_shares) · [`list_wallet_transactions`](wallet.md#command-list_wallet_transactions)
