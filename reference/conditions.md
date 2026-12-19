# Availability conditions

[Directory](README.md) · [How availability works](../docs/availability.md)

Static evidence for build 3869583. Each heading links back to all commands declaring the check. The situation key is the spelling expected in `available_commands`. Reasons are examples, not an exhaustive list.

## AUTOHELM

The automatic approach system is ready.

**Situation** `autohelm` · **Possible reasons** `no_autohelm`

**Commands (1)** [`approach`](nav.md#command-approach)

## BLOCKCHAIN_IN_CLIENT

The player has enabled the in-client blockchain setting. Wallet approval remains separate.

**Situation** `blockchain_in_client` · **Possible reasons** `blockchain_off`

**Commands (5)** [`publish_move_package`](chain.md#command-publish_move_package) · [`set_structure_extension`](chain.md#command-set_structure_extension) · [`preview_dapp_transaction`](dapp.md#command-preview_dapp_transaction) · [`sign_dapp_message`](dapp.md#command-sign_dapp_message) · [`sign_dapp_transaction`](dapp.md#command-sign_dapp_transaction)

## CAN_MOVE

A known ship object needs a positive maximum speed.

**Situation** `can_move` · **Possible reasons** `cannot_move`

**Commands (3)** [`approach`](nav.md#command-approach) · [`fly_to`](nav.md#command-fly_to) · [`set_throttle`](nav.md#command-set_throttle)

## CHARGES

A fitted module supplies the reload ability.

**Situation** `fits:reload` · **Possible reasons** `no_module`

**Commands (1)** [`list_charges`](ship.md#command-list_charges)

## DEATH_SCREEN

A death screen is present.

**Situation** `death_screen` · **Possible reasons** `no_death_screen`

**Commands (1)** [`sever_connection`](respawn.md#command-sever_connection)

## DEPLOY

A fitted module with a usable deployment ability exists.

**Situation** `module:deploy` · **Possible reasons** `no_module`, `empty`, `cooldown`, `none_ready`

**Commands (1)** [`deploy`](ship.md#command-deploy)

## DIRECTIONAL_SCAN

Some fitted module can scan now. A running scan can prevent a new one.

**Situation** `module:directional_scan` · **Possible reasons** `no_module`, `busy`, `none_ready`

**Commands (1)** [`directional_scan`](scan.md#command-directional_scan)

## DOCKED_ANYWHERE

A docking point exists or the game reports docking or docked.

**Situation** `docked_anywhere` · **Possible reasons** `not_docked`

**Commands (1)** [`undock`](nav.md#command-undock)

## DOCK_HOLD

A dock hold is present or the current dock advertises cargo access.

**Situation** `dock_hold` · **Possible reasons** `no_hold`

**Commands (2)** [`list_dock_hold`](cargo.md#command-list_dock_hold) · [`take_from_dock`](cargo.md#command-take_from_dock)

## FLEET_BOSS

The current character is the fleet boss.

**Situation** `fleet_boss` · **Possible reasons** `not_fleet_boss`

**Commands (3)** [`answer_fleet_join_request`](fleet.md#command-answer_fleet_join_request) · [`list_fleet_join_requests`](fleet.md#command-list_fleet_join_requests) · [`make_fleet_leader`](fleet.md#command-make_fleet_leader)

## FLEET_COMMANDER

The character is fleet leader, wing commander or squad commander.

**Situation** `fleet_commander` · **Possible reasons** `not_fleet_commander`

**Commands (1)** [`warp_fleet_to`](fleet.md#command-warp_fleet_to)

## HARDPOINTS

This build has retired hardpoints. See list_exterior_spots.

**Situation** `hardpoints` · **Possible reasons** `removed`

**Commands (1)** [`list_hardpoints`](ship.md#command-list_hardpoints)

## HAS_FUEL

A reported fuel amount must be positive. A missing measurement is inconclusive.

**Situation** `has_fuel` · **Possible reasons** `no_fuel`

**Commands (5)** [`warp_fleet_to`](fleet.md#command-warp_fleet_to) · [`warp_to_member`](fleet.md#command-warp_to_member) · [`warp_to`](nav.md#command-warp_to) · [`warp_to_beacon`](nav.md#command-warp_to_beacon) · [`warp_to_structure`](nav.md#command-warp_to_structure)

## INDUSTRY

A fitted module supplies the recipe-listing ability. This does not check readiness for a job.

**Situation** `fits:digital_chemistry_list_recipes` · **Possible reasons** `no_module`

**Commands (1)** [`list_recipes`](industry.md#command-list_recipes)

## INVITE_OPEN

A fleet invitation is pending.

**Situation** `fleet_invite` · **Possible reasons** `no_invite`

**Commands (1)** [`respond_fleet_invite`](fleet.md#command-respond_fleet_invite)

## IN_FLEET

The character belongs to a fleet.

**Situation** `in_fleet` · **Possible reasons** `not_in_fleet`

**Commands (27)** [`advertise_fleet`](fleet.md#command-advertise_fleet) · [`answer_fleet_join_request`](fleet.md#command-answer_fleet_join_request) · [`clear_watchlist`](fleet.md#command-clear_watchlist) · [`create_squad`](fleet.md#command-create_squad) · [`create_wing`](fleet.md#command-create_wing) · [`delete_squad`](fleet.md#command-delete_squad) · [`delete_wing`](fleet.md#command-delete_wing) · [`fleet_broadcast`](fleet.md#command-fleet_broadcast) · [`get_fleet_structure`](fleet.md#command-get_fleet_structure) · [`invite_to_fleet`](fleet.md#command-invite_to_fleet) · [`kick_fleet_member`](fleet.md#command-kick_fleet_member) · [`leave_fleet`](fleet.md#command-leave_fleet) · [`list_fleet_broadcasts`](fleet.md#command-list_fleet_broadcasts) · [`list_fleet_join_requests`](fleet.md#command-list_fleet_join_requests) · [`list_fleet_moves`](fleet.md#command-list_fleet_moves) · [`make_fleet_leader`](fleet.md#command-make_fleet_leader) · [`move_fleet_member`](fleet.md#command-move_fleet_member) · [`regroup_fleet`](fleet.md#command-regroup_fleet) · [`remove_fleet_advert`](fleet.md#command-remove_fleet_advert) · [`rename_squad`](fleet.md#command-rename_squad) · [`rename_wing`](fleet.md#command-rename_wing) · [`set_auto_join_squad`](fleet.md#command-set_auto_join_squad) · [`set_takes_fleet_warp`](fleet.md#command-set_takes_fleet_warp) · [`tag_target`](fleet.md#command-tag_target) · [`warp_fleet_to`](fleet.md#command-warp_fleet_to) · [`warp_to_member`](fleet.md#command-warp_to_member) · [`watch_squad`](fleet.md#command-watch_squad)

## KEEPER_MESSAGE

A Keeper message exists.

**Situation** `keeper_message` · **Possible reasons** `no_message`

**Commands (1)** [`dismiss_keeper_message`](keeper.md#command-dismiss_keeper_message)

## MAGNET_NOT_CAPTURED

The docking magnet has not captured the pair. A refusal can include MagnetCaptured.

**Situation** `magnet_not_captured` · **Possible reasons** `refused`

**Commands (1)** [`cancel_docking`](nav.md#command-cancel_docking)

## NEST_OFFERS_IT

This build always refuses the operation with game reason NotOffered.

**Situation** `nest_offers_it` · **Possible reasons** `refused`

**Commands (4)** [`awaken_shell`](shell.md#command-awaken_shell) · [`rename_shell`](shell.md#command-rename_shell) · [`sedate_shell`](shell.md#command-sedate_shell) · [`take_shell_from_nest`](shell.md#command-take_shell_from_nest)

## NOT_IN_FLEET

The character has no current fleet.

**Situation** `not_in_fleet` · **Possible reasons** `in_fleet`

**Commands (1)** [`create_fleet`](fleet.md#command-create_fleet)

## NOT_IN_GAME

No active character is selected.

**Situation** `not_in_game` · **Possible reasons** `already_in_game`

**Commands (1)** [`enter_game`](account.md#command-enter_game)

## NOT_IN_WARP

The stop check permits alignment unless actual warp or movement above the ordinary speed limit is detected in warp mode.

**Situation** `not_in_warp` · **Possible reasons** `warping`

**Commands (1)** [`stop`](nav.md#command-stop)

## NOT_LEAPING

The Leap mechanism is disengaged.

**Situation** `not_leaping` · **Possible reasons** `leap_engaged`

**Commands (2)** [`fly_to`](nav.md#command-fly_to) · [`set_throttle`](nav.md#command-set_throttle)

## NOT_OVERLOADED

For a nonzero reported capacity, used cargo volume cannot exceed it.

**Situation** `not_overloaded` · **Possible reasons** `cargo_overloaded`

**Commands (5)** [`warp_fleet_to`](fleet.md#command-warp_fleet_to) · [`warp_to_member`](fleet.md#command-warp_to_member) · [`warp_to`](nav.md#command-warp_to) · [`warp_to_beacon`](nav.md#command-warp_to_beacon) · [`warp_to_structure`](nav.md#command-warp_to_structure)

## NOT_SCRAMBLED

Ship vitals do not report disruption.

**Situation** `not_scrambled` · **Possible reasons** `warp_scrambled`

**Commands (4)** [`warp_to_member`](fleet.md#command-warp_to_member) · [`warp_to`](nav.md#command-warp_to) · [`warp_to_beacon`](nav.md#command-warp_to_beacon) · [`warp_to_structure`](nav.md#command-warp_to_structure)

## NOT_WARPING

The ship is outside the warp movement mode.

**Situation** `not_warping` · **Possible reasons** `warping`

**Commands (34)** [`build_structure`](build.md#command-build_structure) · [`check_placement`](build.md#command-check_placement) · [`jettison`](cargo.md#command-jettison) · [`launch_item`](cargo.md#command-launch_item) · [`list_container`](cargo.md#command-list_container) · [`loot`](cargo.md#command-loot) · [`put_in_storage`](cargo.md#command-put_in_storage) · [`take`](cargo.md#command-take) · [`take_from_container`](cargo.md#command-take_from_container) · [`take_from_storage`](cargo.md#command-take_from_storage) · [`fire_weapon`](combat.md#command-fire_weapon) · [`lock_target`](combat.md#command-lock_target) · [`warp_fleet_to`](fleet.md#command-warp_fleet_to) · [`warp_to_member`](fleet.md#command-warp_to_member) · [`deliver_section`](industry.md#command-deliver_section) · [`jettison_industry_items`](industry.md#command-jettison_industry_items) · [`jettison_section`](industry.md#command-jettison_section) · [`start_mining`](mining.md#command-start_mining) · [`approach`](nav.md#command-approach) · [`board_ship`](nav.md#command-board_ship) · [`dock`](nav.md#command-dock) · [`fly_to`](nav.md#command-fly_to) · [`jump`](nav.md#command-jump) · [`jump_drive`](nav.md#command-jump_drive) · [`jump_gate`](nav.md#command-jump_gate) · [`set_flight_input`](nav.md#command-set_flight_input) · [`set_throttle`](nav.md#command-set_throttle) · [`warp_to`](nav.md#command-warp_to) · [`warp_to_beacon`](nav.md#command-warp_to_beacon) · [`warp_to_structure`](nav.md#command-warp_to_structure) · [`directional_scan`](scan.md#command-directional_scan) · [`deploy`](ship.md#command-deploy) · [`detach_section`](ship.md#command-detach_section) · [`set_root_section`](ship.md#command-set_root_section)

## NO_MESSAGE_BOX

No message-box prompt is blocking this operation. Check list_prompts without answering it.

**Situation** `no_message_box` · **Possible reasons** `blocked_by_prompt`

**Commands (7)** [`jettison`](cargo.md#command-jettison) · [`loot`](cargo.md#command-loot) · [`move_to_container`](cargo.md#command-move_to_container) · [`put_in_storage`](cargo.md#command-put_in_storage) · [`split_stack`](cargo.md#command-split_stack) · [`take_from_container`](cargo.md#command-take_from_container) · [`take_from_storage`](cargo.md#command-take_from_storage)

## RESPAWN_MAP

The game is offering respawn locations.

**Situation** `respawn_map` · **Possible reasons** `not_choosing`

**Commands (1)** [`respawn_at`](respawn.md#command-respawn_at)

## SELF_DESTRUCTING

The game currently offers cancellation.

**Situation** `self_destructing` · **Possible reasons** `not_self_destructing`

**Commands (1)** [`abort_self_destruct`](ship.md#command-abort_self_destruct)

## SHIP

A ship item is assigned. This alone says nothing about its presence in space.

**Situation** `ship` · **Possible reasons** `no_ship`

**Commands (56)** [`open_view`](api.md#command-open_view) · [`list_build_options`](build.md#command-list_build_options) · [`list_cargo`](cargo.md#command-list_cargo) · [`move_to_container`](cargo.md#command-move_to_container) · [`split_stack`](cargo.md#command-split_stack) · [`stack_all`](cargo.md#command-stack_all) · [`activate_module`](combat.md#command-activate_module) · [`deactivate_module`](combat.md#command-deactivate_module) · [`get_beam_end`](combat.md#command-get_beam_end) · [`ready_module`](combat.md#command-ready_module) · [`stop_weapon`](combat.md#command-stop_weapon) · [`collect_output`](industry.md#command-collect_output) · [`list_industry`](industry.md#command-list_industry) · [`list_recipes`](industry.md#command-list_recipes) · [`pause_job`](industry.md#command-pause_job) · [`preview_recipe`](industry.md#command-preview_recipe) · [`resume_job`](industry.md#command-resume_job) · [`select_industry_module`](industry.md#command-select_industry_module) · [`start_job`](industry.md#command-start_job) · [`stop_job`](industry.md#command-stop_job) · [`get_beam_state`](mining.md#command-get_beam_state) · [`stop_mining`](mining.md#command-stop_mining) · [`get_flight_input`](nav.md#command-get_flight_input) · [`create_crown`](shell.md#command-create_crown) · [`fit_crown`](shell.md#command-fit_crown) · [`fit_raiment`](shell.md#command-fit_raiment) · [`get_temperature`](shell.md#command-get_temperature) · [`abort_self_destruct`](ship.md#command-abort_self_destruct) · [`clear_spent_charges`](ship.md#command-clear_spent_charges) · [`get_room_ammo`](ship.md#command-get_room_ammo) · [`get_ship_stats`](ship.md#command-get_ship_stats) · [`get_transponder_mode`](ship.md#command-get_transponder_mode) · [`get_vitals`](ship.md#command-get_vitals) · [`install_exterior_module`](ship.md#command-install_exterior_module) · [`install_module`](ship.md#command-install_module) · [`link_modules`](ship.md#command-link_modules) · [`list_abilities`](ship.md#command-list_abilities) · [`list_charges`](ship.md#command-list_charges) · [`list_exterior_spots`](ship.md#command-list_exterior_spots) · [`list_fit_spots`](ship.md#command-list_fit_spots) · [`list_module_links`](ship.md#command-list_module_links) · [`list_modules`](ship.md#command-list_modules) · [`load_charge`](ship.md#command-load_charge) · [`load_turret_from_rack`](ship.md#command-load_turret_from_rack) · [`move_module`](ship.md#command-move_module) · [`refuel`](ship.md#command-refuel) · [`self_destruct`](ship.md#command-self_destruct) · [`set_module_online`](ship.md#command-set_module_online) · [`set_room_ammo`](ship.md#command-set_room_ammo) · [`set_ship_power`](ship.md#command-set_ship_power) · [`set_transponder_mode`](ship.md#command-set_transponder_mode) · [`swap_worn_charges`](ship.md#command-swap_worn_charges) · [`uninstall_module`](ship.md#command-uninstall_module) · [`unlink_modules`](ship.md#command-unlink_modules) · [`unload_charge`](ship.md#command-unload_charge) · [`use_item`](ship.md#command-use_item)

## SHIP_POWERED

Ship power is not explicitly off.

**Situation** `ship_powered` · **Possible reasons** `ship_powered_off`

**Commands (10)** [`warp_fleet_to`](fleet.md#command-warp_fleet_to) · [`warp_to_member`](fleet.md#command-warp_to_member) · [`approach`](nav.md#command-approach) · [`fly_to`](nav.md#command-fly_to) · [`set_flight_input`](nav.md#command-set_flight_input) · [`set_throttle`](nav.md#command-set_throttle) · [`warp_to`](nav.md#command-warp_to) · [`warp_to_beacon`](nav.md#command-warp_to_beacon) · [`warp_to_structure`](nav.md#command-warp_to_structure) · [`set_module_online`](ship.md#command-set_module_online)

## SPACE

A ship is assigned and the local simulation has its object.

**Situation** `in_space` · **Possible reasons** `no_ship`, `not_in_space`

**Commands (109)** [`build_structure`](build.md#command-build_structure) · [`cancel_construction`](build.md#command-cancel_construction) · [`check_placement`](build.md#command-check_placement) · [`deposit_fuel`](build.md#command-deposit_fuel) · [`deposit_items`](build.md#command-deposit_items) · [`dismantle_structure`](build.md#command-dismantle_structure) · [`get_deposit`](build.md#command-get_deposit) · [`get_gate`](build.md#command-get_gate) · [`get_turret`](build.md#command-get_turret) · [`link_gate`](build.md#command-link_gate) · [`load_turret`](build.md#command-load_turret) · [`publish_location`](build.md#command-publish_location) · [`rename_structure`](build.md#command-rename_structure) · [`set_gate_destination`](build.md#command-set_gate_destination) · [`set_structure_online`](build.md#command-set_structure_online) · [`set_structure_transponder`](build.md#command-set_structure_transponder) · [`unlink_gate`](build.md#command-unlink_gate) · [`activate_trade_protocol`](cargo.md#command-activate_trade_protocol) · [`buy_from_trader`](cargo.md#command-buy_from_trader) · [`buy_lenses`](cargo.md#command-buy_lenses) · [`get_relay`](cargo.md#command-get_relay) · [`get_trader`](cargo.md#command-get_trader) · [`jettison`](cargo.md#command-jettison) · [`launch_item`](cargo.md#command-launch_item) · [`list_container`](cargo.md#command-list_container) · [`list_storage`](cargo.md#command-list_storage) · [`loot`](cargo.md#command-loot) · [`put_in_storage`](cargo.md#command-put_in_storage) · [`repackage_item`](cargo.md#command-repackage_item) · [`sell_feral_data`](cargo.md#command-sell_feral_data) · [`sell_to_trader`](cargo.md#command-sell_to_trader) · [`take`](cargo.md#command-take) · [`take_from_container`](cargo.md#command-take_from_container) · [`take_from_storage`](cargo.md#command-take_from_storage) · [`find_services`](chain.md#command-find_services) · [`get_structure_chain`](chain.md#command-get_structure_chain) · [`read_dapp_page`](chain.md#command-read_dapp_page) · [`aim_weapon`](combat.md#command-aim_weapon) · [`cancel_lock`](combat.md#command-cancel_lock) · [`fire_weapon`](combat.md#command-fire_weapon) · [`lock_target`](combat.md#command-lock_target) · [`select_target`](combat.md#command-select_target) · [`regroup_fleet`](fleet.md#command-regroup_fleet) · [`tag_target`](fleet.md#command-tag_target) · [`warp_fleet_to`](fleet.md#command-warp_fleet_to) · [`warp_to_member`](fleet.md#command-warp_to_member) · [`deliver_section`](industry.md#command-deliver_section) · [`jettison_industry_items`](industry.md#command-jettison_industry_items) · [`jettison_section`](industry.md#command-jettison_section) · [`list_deliver_ports`](industry.md#command-list_deliver_ports) · [`aim_mining`](mining.md#command-aim_mining) · [`get_rock_analysis`](mining.md#command-get_rock_analysis) · [`start_mining`](mining.md#command-start_mining) · [`approach`](nav.md#command-approach) · [`berth`](nav.md#command-berth) · [`board_berthed_ship`](nav.md#command-board_berthed_ship) · [`board_ship`](nav.md#command-board_ship) · [`cancel_docking`](nav.md#command-cancel_docking) · [`cast_abort`](nav.md#command-cast_abort) · [`cast_commit`](nav.md#command-cast_commit) · [`cast_plot`](nav.md#command-cast_plot) · [`dock`](nav.md#command-dock) · [`eject_berthed_ship`](nav.md#command-eject_berthed_ship) · [`fly_to`](nav.md#command-fly_to) · [`get_berth`](nav.md#command-get_berth) · [`get_cast_quote`](nav.md#command-get_cast_quote) · [`get_cast_status`](nav.md#command-get_cast_status) · [`get_collision_shapes`](nav.md#command-get_collision_shapes) · [`get_direction`](nav.md#command-get_direction) · [`get_dock_status`](nav.md#command-get_dock_status) · [`get_jump_drive_range`](nav.md#command-get_jump_drive_range) · [`get_merge_preview`](nav.md#command-get_merge_preview) · [`initiate_static_cast`](nav.md#command-initiate_static_cast) · [`jump`](nav.md#command-jump) · [`jump_drive`](nav.md#command-jump_drive) · [`jump_gate`](nav.md#command-jump_gate) · [`launch_berthed_ship`](nav.md#command-launch_berthed_ship) · [`list_beacons`](nav.md#command-list_beacons) · [`list_cast_targets`](nav.md#command-list_cast_targets) · [`list_collision_objects`](nav.md#command-list_collision_objects) · [`list_dock_ports`](nav.md#command-list_dock_ports) · [`list_nearby`](nav.md#command-list_nearby) · [`list_overview`](nav.md#command-list_overview) · [`list_visible_structures`](nav.md#command-list_visible_structures) · [`look_around`](nav.md#command-look_around) · [`merge_section`](nav.md#command-merge_section) · [`set_flight_input`](nav.md#command-set_flight_input) · [`set_route`](nav.md#command-set_route) · [`set_throttle`](nav.md#command-set_throttle) · [`stop`](nav.md#command-stop) · [`undock_berth`](nav.md#command-undock_berth) · [`warp_to`](nav.md#command-warp_to) · [`warp_to_beacon`](nav.md#command-warp_to_beacon) · [`warp_to_structure`](nav.md#command-warp_to_structure) · [`directional_scan`](scan.md#command-directional_scan) · [`list_signatures`](scan.md#command-list_signatures) · [`activate_shell`](shell.md#command-activate_shell) · [`ascend`](shell.md#command-ascend) · [`awaken_shell`](shell.md#command-awaken_shell) · [`crown_shell`](shell.md#command-crown_shell) · [`list_nest`](shell.md#command-list_nest) · [`rename_shell`](shell.md#command-rename_shell) · [`sedate_shell`](shell.md#command-sedate_shell) · [`store_shell_in_nest`](shell.md#command-store_shell_in_nest) · [`take_shell_from_nest`](shell.md#command-take_shell_from_nest) · [`uncrown_shell`](shell.md#command-uncrown_shell) · [`deploy`](ship.md#command-deploy) · [`detach_section`](ship.md#command-detach_section) · [`set_root_section`](ship.md#command-set_root_section)

## SYSTEM_LOADED

The local simulation matches the current system. It can lag behind a jump.

**Situation** `system_loaded` · **Possible reasons** `system_loading`

**Commands (11)** [`approach`](nav.md#command-approach) · [`dock`](nav.md#command-dock) · [`fly_to`](nav.md#command-fly_to) · [`jump`](nav.md#command-jump) · [`jump_drive`](nav.md#command-jump_drive) · [`list_landmarks`](nav.md#command-list_landmarks) · [`list_ships`](nav.md#command-list_ships) · [`list_sites`](nav.md#command-list_sites) · [`warp_to`](nav.md#command-warp_to) · [`warp_to_beacon`](nav.md#command-warp_to_beacon) · [`warp_to_structure`](nav.md#command-warp_to_structure)

## TARGET_LOCKED

The current target list contains at least one completed lock.

**Situation** `target_locked` · **Possible reasons** `nothing_locked`

**Commands (2)** [`select_target`](combat.md#command-select_target) · [`unlock_target`](combat.md#command-unlock_target)

## TRANSPONDER

A fitted module has a usable transponder configuration ability.

**Situation** `module:iff_reconfigure` · **Possible reasons** `no_module`, `none_ready`

**Commands (2)** [`get_transponder_mode`](ship.md#command-get_transponder_mode) · [`set_transponder_mode`](ship.md#command-set_transponder_mode)

## UNDOCKED

Neither docked nor in the process of docking.

**Situation** `undocked` · **Possible reasons** `docked`

**Commands (42)** [`build_structure`](build.md#command-build_structure) · [`check_placement`](build.md#command-check_placement) · [`load_turret`](build.md#command-load_turret) · [`activate_trade_protocol`](cargo.md#command-activate_trade_protocol) · [`buy_from_trader`](cargo.md#command-buy_from_trader) · [`buy_lenses`](cargo.md#command-buy_lenses) · [`get_relay`](cargo.md#command-get_relay) · [`get_trader`](cargo.md#command-get_trader) · [`jettison`](cargo.md#command-jettison) · [`list_container`](cargo.md#command-list_container) · [`list_storage`](cargo.md#command-list_storage) · [`loot`](cargo.md#command-loot) · [`put_in_storage`](cargo.md#command-put_in_storage) · [`sell_feral_data`](cargo.md#command-sell_feral_data) · [`sell_to_trader`](cargo.md#command-sell_to_trader) · [`take`](cargo.md#command-take) · [`take_from_container`](cargo.md#command-take_from_container) · [`take_from_storage`](cargo.md#command-take_from_storage) · [`fire_weapon`](combat.md#command-fire_weapon) · [`regroup_fleet`](fleet.md#command-regroup_fleet) · [`tag_target`](fleet.md#command-tag_target) · [`warp_fleet_to`](fleet.md#command-warp_fleet_to) · [`warp_to_member`](fleet.md#command-warp_to_member) · [`start_mining`](mining.md#command-start_mining) · [`approach`](nav.md#command-approach) · [`board_ship`](nav.md#command-board_ship) · [`dock`](nav.md#command-dock) · [`fly_to`](nav.md#command-fly_to) · [`get_collision_shapes`](nav.md#command-get_collision_shapes) · [`jump`](nav.md#command-jump) · [`jump_drive`](nav.md#command-jump_drive) · [`jump_gate`](nav.md#command-jump_gate) · [`list_collision_objects`](nav.md#command-list_collision_objects) · [`list_dock_ports`](nav.md#command-list_dock_ports) · [`look_around`](nav.md#command-look_around) · [`set_flight_input`](nav.md#command-set_flight_input) · [`set_route`](nav.md#command-set_route) · [`set_throttle`](nav.md#command-set_throttle) · [`stop`](nav.md#command-stop) · [`warp_to`](nav.md#command-warp_to) · [`warp_to_beacon`](nav.md#command-warp_to_beacon) · [`warp_to_structure`](nav.md#command-warp_to_structure)

## WARP_ALLOWED

The game has not replaced warp with casting. Check availability in the current session.

**Situation** `warp_allowed` · **Possible reasons** `warp_replaced`

**Commands (5)** [`warp_fleet_to`](fleet.md#command-warp_fleet_to) · [`warp_to_member`](fleet.md#command-warp_to_member) · [`warp_to`](nav.md#command-warp_to) · [`warp_to_beacon`](nav.md#command-warp_to_beacon) · [`warp_to_structure`](nav.md#command-warp_to_structure)

## WARP_ENGINE

The warp engine is fitted and online.

**Situation** `warp_engine` · **Possible reasons** `no_engine`, `engine_offline`

**Commands (5)** [`warp_fleet_to`](fleet.md#command-warp_fleet_to) · [`warp_to_member`](fleet.md#command-warp_to_member) · [`warp_to`](nav.md#command-warp_to) · [`warp_to_beacon`](nav.md#command-warp_to_beacon) · [`warp_to_structure`](nav.md#command-warp_to_structure)

## Module activate_module

At least one fitted module currently supports this command. The check does not validate a specific module ID.

**Situation** `command:activate_module` · **Possible reasons** `no_module`, `none_ready`

**Commands (1)** [`activate_module`](combat.md#command-activate_module)

## Module collect_output

At least one fitted module currently supports this command. The check does not validate a specific module ID.

**Situation** `command:collect_output` · **Possible reasons** `no_module`, `none_ready`

**Commands (1)** [`collect_output`](industry.md#command-collect_output)

## Module deactivate_module

At least one fitted module currently supports this command. The check does not validate a specific module ID.

**Situation** `command:deactivate_module` · **Possible reasons** `no_module`, `none_ready`

**Commands (1)** [`deactivate_module`](combat.md#command-deactivate_module)

## Module fire_weapon

At least one fitted module currently supports this command. The check does not validate a specific module ID.

**Situation** `command:fire_weapon` · **Possible reasons** `no_module`, `none_ready`

**Commands (1)** [`fire_weapon`](combat.md#command-fire_weapon)

## Module jettison_industry_items

At least one fitted module currently supports this command. The check does not validate a specific module ID.

**Situation** `command:jettison_industry_items` · **Possible reasons** `no_module`, `none_ready`

**Commands (1)** [`jettison_industry_items`](industry.md#command-jettison_industry_items)

## Module load_charge

At least one fitted module currently supports this command. The check does not validate a specific module ID.

**Situation** `command:load_charge` · **Possible reasons** `no_module`, `none_ready`

**Commands (1)** [`load_charge`](ship.md#command-load_charge)

## Module pause_job

At least one fitted module currently supports this command. The check does not validate a specific module ID.

**Situation** `command:pause_job` · **Possible reasons** `no_module`, `none_ready`

**Commands (1)** [`pause_job`](industry.md#command-pause_job)

## Module preview_recipe

At least one fitted module currently supports this command. The check does not validate a specific module ID.

**Situation** `command:preview_recipe` · **Possible reasons** `no_module`, `none_ready`

**Commands (1)** [`preview_recipe`](industry.md#command-preview_recipe)

## Module resume_job

At least one fitted module currently supports this command. The check does not validate a specific module ID.

**Situation** `command:resume_job` · **Possible reasons** `no_module`, `none_ready`

**Commands (1)** [`resume_job`](industry.md#command-resume_job)

## Module start_job

At least one fitted module currently supports this command. The check does not validate a specific module ID.

**Situation** `command:start_job` · **Possible reasons** `no_module`, `none_ready`

**Commands (1)** [`start_job`](industry.md#command-start_job)

## Module start_mining

At least one fitted module currently supports this command. The check does not validate a specific module ID.

**Situation** `command:start_mining` · **Possible reasons** `no_module`, `none_ready`

**Commands (1)** [`start_mining`](mining.md#command-start_mining)

## Module stop_job

At least one fitted module currently supports this command. The check does not validate a specific module ID.

**Situation** `command:stop_job` · **Possible reasons** `no_module`, `none_ready`

**Commands (1)** [`stop_job`](industry.md#command-stop_job)

## Module unload_charge

At least one fitted module currently supports this command. The check does not validate a specific module ID.

**Situation** `command:unload_charge` · **Possible reasons** `no_module`, `none_ready`

**Commands (1)** [`unload_charge`](ship.md#command-unload_charge)
