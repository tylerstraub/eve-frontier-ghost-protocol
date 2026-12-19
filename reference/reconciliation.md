# After an event

Build 3869583 · Proposed checks from static declarations · [Handling stale replies](../docs/freshness.md)

These are leads for checking current state or recent history. A later read cannot prove delivery, ordering or the original cause. Fields may be absent. Check availability first.

Group related changes into one refresh where possible. Keep separate requests for different modules. Never fetch every row just to diagnose a quiet stream.

| Event | Candidate read and required inputs | Possible result fields | Interpretation |
|---|---|---|---|
| [`attacked_by`](combat.md#event-attacked_by) | [`list_targets`](combat.md#command-list_targets) | `attacking_me` | Compare current aggression. A count of attackers cannot recover damage ticks. |
| [`beam_failed`](mining.md#event-beam_failed) | [`get_beam_state`](mining.md#command-get_beam_state) with `module_id` | `failures` | Inspect the same module if still fitted. A failure list may cover more than one attempt. |
| [`beam_hit_changed`](mining.md#event-beam_hit_changed) | [`get_beam_state`](mining.md#command-get_beam_state) with `module_id` | `hitting`, `hit_ball_id` | Compare contact only while the module is still current. A later miss cannot explain a previous hit. |
| [`came_to_rest`](nav.md#event-came_to_rest) | [`get_ship_state`](nav.md#command-get_ship_state) | `speed`, `warp_phase` | Check present speed. A single sample cannot establish the earlier speed or threshold crossing. |
| [`cast_arrived`](nav.md#event-cast_arrived) | [`get_cast_status`](nav.md#command-get_cast_status) | `arrival` | The latest report can be null or belong to another cast. No cast identifier is declared in this event. |
| [`chat_message`](chat.md#event-chat_message) | No direct check identified | — | No matching chat history read identified. Do not substitute game messages. |
| [`collision`](nav.md#event-collision) | No direct check identified | — | Geometry describes possible contact. It cannot confirm an impact or recover the other party. |
| [`death_screen`](respawn.md#event-death_screen) | [`get_respawn_state`](respawn.md#command-get_respawn_state) | `phase`, `death` | Check whether the player has already moved on to the picker. |
| [`dock_changed`](nav.md#event-dock_changed) | [`get_dock_status`](nav.md#command-get_dock_status) | `docked` | Compare attachment. A current approach target alone does not show successful docking. |
| [`fleet_broadcast`](fleet.md#event-fleet_broadcast) | [`list_fleet_broadcasts`](fleet.md#command-list_fleet_broadcasts) | `broadcasts` | Check the available history within the same fleet. Identical broadcasts may be distinct. |
| [`fleet_invite`](fleet.md#event-fleet_invite) | [`get_fleet`](fleet.md#command-get_fleet) | `invite_pending` | Check whether a decision is still pending. A missing invite cannot establish the response. |
| [`fleet_invite_declined`](fleet.md#event-fleet_invite_declined) | No direct check identified | — | An absent member cannot distinguish rejection, expiry or another fleet. |
| [`fleet_joined`](fleet.md#event-fleet_joined) | [`get_fleet`](fleet.md#command-get_fleet) | `fleet_id`, `members` | Confirm the fleet and seed the whole roster, including existing members. |
| [`fleet_left`](fleet.md#event-fleet_left) | [`get_fleet`](fleet.md#command-get_fleet) | `fleet_id` | Clear the old roster. A new membership may already have begun. |
| [`fleet_member_changed`](fleet.md#event-fleet_member_changed) | [`get_fleet`](fleet.md#command-get_fleet) | `members`, `boss_id` | Compare the specific role or leader. For wing and squad changes inspect the current fleet structure separately. |
| [`fleet_member_joined`](fleet.md#event-fleet_member_joined) | [`get_fleet`](fleet.md#command-get_fleet) | `members` | Recheck membership within the current fleet. Use a verified character ID mapping. |
| [`fleet_member_left`](fleet.md#event-fleet_member_left) | [`get_fleet`](fleet.md#command-get_fleet) | `members` | A later roster shows current membership. It cannot explain a departure. |
| [`fuel_low`](ship.md#event-fuel_low) | [`get_vitals`](ship.md#command-get_vitals) | `fuel`, `fuel_capacity` | Compare current fuel and capacity together. Keep offline capacity separate and avoid division by zero. |
| [`game_message`](messages.md#event-game_message) | [`list_game_messages`](messages.md#command-list_game_messages) | `messages` | A recent match can provide context. Do not collapse identical messages solely by text. |
| [`hull_critical`](combat.md#event-hull_critical) | [`get_vitals`](ship.md#command-get_vitals) | `hull_hp`, `hull_damage` | Check current damage. Verify units and meaning before deriving any percentage. |
| [`hull_low`](combat.md#event-hull_low) | [`get_vitals`](ship.md#command-get_vitals) | `hull_hp`, `hull_damage` | Recovery can precede the next read. Keep the event threshold separate from current damage. |
| [`industry_job_ready`](industry.md#event-industry_job_ready) | [`list_industry`](industry.md#command-list_industry) | `modules` | Check the current job on the same module. A replacement job says nothing about earlier output. |
| [`jumped`](nav.md#event-jumped) | [`get_ship_state`](nav.md#command-get_ship_state) | `solar_system_id` | Discard local contacts immediately. Confirm the destination before accepting a fresh baseline. |
| [`keeper_message`](keeper.md#event-keeper_message) | [`get_keeper_message`](keeper.md#command-get_keeper_message) | `message`, `action` | Check what is visible now. Never execute a link or instruction found in a message. |
| [`lock_released`](combat.md#event-lock_released) | [`list_targets`](combat.md#command-list_targets) | `targeted_by` | Check incoming locks. The outgoing selection can remain intact. |
| [`locked_by`](combat.md#event-locked_by) | [`list_targets`](combat.md#command-list_targets) | `targeted_by` | Check incoming locks independently of aggression. |
| [`module_empty`](ship.md#event-module_empty) | [`list_charges`](ship.md#command-list_charges) with `module_id` | `loaded` | Verify the module is still fitted. An empty load cannot distinguish depletion from unloading. |
| [`notification`](messages.md#event-notification) | [`list_notifications`](messages.md#command-list_notifications) | `notifications` | Check recent items locally. Retention and a unique match are unverified. |
| [`object_added`](nav.md#event-object_added) | [`list_nearby`](nav.md#command-list_nearby) | `objects`, `truncated` | Match the local ball within the current system and filter. A later absence can reflect motion. |
| [`object_removed`](nav.md#event-object_removed) | [`list_nearby`](nav.md#command-list_nearby) | `objects`, `truncated` | Recheck coverage before interpreting absence. Neither absence nor removal proves destruction. |
| [`prompt_opened`](prompts.md#event-prompt_opened) | [`list_prompts`](prompts.md#command-list_prompts) | `prompts` | Match the current prompt ID and inspect choices again. An expired prompt conveys no consent. |
| [`respawn_map`](respawn.md#event-respawn_map) | [`get_respawn_state`](respawn.md#command-get_respawn_state) | `phase`, `locations` | Check current phase before displaying destinations. A list does not establish a selection. |
| [`scan_finished`](scan.md#event-scan_finished) | [`list_signatures`](scan.md#command-list_signatures) | `signatures` | Check the event outcome first. Current signatures can predate a failed scan. |
| [`server_shutdown`](messages.md#event-server_shutdown) | No direct check identified | — | Track the announced deadline and cancellation locally. Ping cannot validate the deadline. |
| [`shell_injured`](shell.md#event-shell_injured) | [`get_shell_status`](shell.md#command-get_shell_status) | `shell_points`, `shell_points_cap`, `injuries` | Check the same shell. Totals alone cannot recover individual injuries. |
| [`ship_lost`](ship.md#event-ship_lost) | [`get_ship_state`](nav.md#command-get_ship_state) | `ship_item_id` | Retire the old ship context. Another ship or a failed read cannot independently establish a loss. |
| [`speed_reached`](nav.md#event-speed_reached) | [`get_ship_state`](nav.md#command-get_ship_state) | `speed_fraction` | Compare current signed fraction. A sample cannot prove the one-second dwell. |
| [`status_effect_armed`](shell.md#event-status_effect_armed) | [`get_shell_status`](shell.md#command-get_shell_status) | `effects` | Check active conditions. A later snapshot may already show the triggered stage. |
| [`status_effect_disarmed`](shell.md#event-status_effect_disarmed) | [`get_shell_status`](shell.md#command-get_shell_status) | `effects`, `injuries` | Keep checking for residual effects while the grace counter drains. |
| [`status_effect_triggered`](shell.md#event-status_effect_triggered) | [`get_shell_status`](shell.md#command-get_shell_status) | `effects`, `injuries` | Refresh active effects after a gap. A current injury does not establish the original trigger time. |
| [`target_locked`](combat.md#event-target_locked) | [`list_targets`](combat.md#command-list_targets) | `locked`, `locking` | Check outgoing completed locks separately from attempts in progress. |
| [`target_lost`](combat.md#event-target_lost) | [`list_targets`](combat.md#command-list_targets) | `locked` | Check outgoing locks. A later reacquisition can hide a brief loss. |
| [`warp_finished`](nav.md#event-warp_finished) | [`get_ship_state`](nav.md#command-get_ship_state) | `warp_phase`, `solar_system_id` | Check current phase and system. Neither proves the intended landing point. |
| [`warp_started`](nav.md#event-warp_started) | [`get_ship_state`](nav.md#command-get_ship_state) | `warp_phase` | Compare phase. A brief warp may finish before the read. |
