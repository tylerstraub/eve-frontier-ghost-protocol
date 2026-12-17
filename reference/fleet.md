# fleet

[Directory](README.md) · Build 3862672 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command advertise_fleet

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`IN_FLEET`](conditions.md#in_fleet)

**Untrusted output paths** `/advert/name`, `/advert/description`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `name` | `str` | Required | `max_length=32` |
| `description` | `str` | `""` | `max_length=250` |
| `tribe` | `bool` | `true` | — |
| `public` | `bool` | `false` | — |
| `needs_approval` | `bool` | `false` | — |

**Return path** `issued`, `pending`, `advert`

**Inside `advert`** `name`, `description`, `tribe`, `public`, `needs_approval`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_fleet`

## Command answer_fleet_join_request

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`IN_FLEET`](conditions.md#in_fleet), [`FLEET_BOSS`](conditions.md#fleet_boss)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |
| `accept` | `bool` | Required | — |

**Reads for `character_id`** [`list_fleet_join_requests`](fleet.md#command-list_fleet_join_requests)

**Return path** `issued`, `pending`, `character_id`, `accepted`

**Possible game errors** `unknown_request`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_fleet`

## Command apply_to_fleet

`fleet` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `fleet_id` | `int` | Required | — |

**Reads for `fleet_id`** [`list_fleet_adverts`](fleet.md#command-list_fleet_adverts)

**Return path** `issued`, `pending`, `fleet_id`

**Possible game errors** `in_fleet`

**Related names** [`leave_fleet`](fleet.md#command-leave_fleet) · [`respond_fleet_invite`](fleet.md#command-respond_fleet_invite)

## Command clear_watchlist

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`IN_FLEET`](conditions.md#in_fleet)

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

No arguments.

**Partial result** `issued`, `pending`, `settled`, `wings`, `offers`, `watchlist`

The action merges its progress flags with a fresh fleet structure. Check settled before treating the refreshed roster as confirmation.

**Inside `wings[]`** `wing_id`, `name`, `commander_id`, `squads`

**Inside `wings[].squads[]`** `squad_id`, `name`, `commander_id`, `members`, `auto_join`

**Inside `offers`** `create_wing`, `wing_menu`, `squad_menu`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_fleet`

## Command create_fleet

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`NOT_IN_FLEET`](conditions.md#not_in_fleet)

No arguments.

**Return path** `issued`, `pending`, `fleet_id`

**Possible game errors** `in_fleet`

**Related names** [`get_fleet`](fleet.md#command-get_fleet)

## Command create_squad

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`IN_FLEET`](conditions.md#in_fleet)

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `wing_id` | `int` | Required | — |

**Reads for `wing_id`** [`get_fleet_structure`](fleet.md#command-get_fleet_structure)

**Partial result** `issued`, `pending`, `settled`, `wings`, `offers`, `watchlist`

The action merges its progress flags with a fresh fleet structure. Check settled before treating the refreshed roster as confirmation.

**Inside `wings[]`** `wing_id`, `name`, `commander_id`, `squads`

**Inside `wings[].squads[]`** `squad_id`, `name`, `commander_id`, `members`, `auto_join`

**Inside `offers`** `create_wing`, `wing_menu`, `squad_menu`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_fleet`

**Reason prefixes** `unknown_`

## Command create_wing

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`IN_FLEET`](conditions.md#in_fleet)

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

No arguments.

**Partial result** `issued`, `pending`, `settled`, `wings`, `offers`, `watchlist`

The action merges its progress flags with a fresh fleet structure. Check settled before treating the refreshed roster as confirmation.

**Inside `wings[]`** `wing_id`, `name`, `commander_id`, `squads`

**Inside `wings[].squads[]`** `squad_id`, `name`, `commander_id`, `members`, `auto_join`

**Inside `offers`** `create_wing`, `wing_menu`, `squad_menu`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_fleet`

## Command delete_squad

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`IN_FLEET`](conditions.md#in_fleet)

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `squad_id` | `int` | Required | — |

**Reads for `squad_id`** [`get_fleet_structure`](fleet.md#command-get_fleet_structure)

**Partial result** `issued`, `pending`, `settled`, `wings`, `offers`, `watchlist`

The action merges its progress flags with a fresh fleet structure. Check settled before treating the refreshed roster as confirmation.

**Inside `wings[]`** `wing_id`, `name`, `commander_id`, `squads`

**Inside `wings[].squads[]`** `squad_id`, `name`, `commander_id`, `members`, `auto_join`

**Inside `offers`** `create_wing`, `wing_menu`, `squad_menu`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_fleet`

**Reason prefixes** `unknown_`

## Command delete_wing

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`IN_FLEET`](conditions.md#in_fleet)

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `wing_id` | `int` | Required | — |

**Reads for `wing_id`** [`get_fleet_structure`](fleet.md#command-get_fleet_structure)

**Partial result** `issued`, `pending`, `settled`, `wings`, `offers`, `watchlist`

The action merges its progress flags with a fresh fleet structure. Check settled before treating the refreshed roster as confirmation.

**Inside `wings[]`** `wing_id`, `name`, `commander_id`, `squads`

**Inside `wings[].squads[]`** `squad_id`, `name`, `commander_id`, `members`, `auto_join`

**Inside `offers`** `create_wing`, `wing_menu`, `squad_menu`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_fleet`

**Reason prefixes** `unknown_`

## Command fleet_broadcast

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`IN_FLEET`](conditions.md#in_fleet)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `kind` | `str` | Required | — |
| `ball_id` | `int` | `0` | — |
| `solar_system_id` | `int` | `0` | — |

**Return path** `issued`, `pending`, `kind`, `sent`

**Inside `sent`** `ball_id`, `char_id`, `char_name`, `label`, `name`, `solar_system_id`, `time`

**Possible game errors** `unknown_broadcast`, `needs_target`, `needs_system`, `too_soon`, `not_sent`

**Related names** [`warp_to`](nav.md#command-warp_to)

## Command get_fleet

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/members/*/name`

No arguments.

**Return path** `fleet_id`, `members`, `boss_id`, `takes_fleet_warp`, `invite_pending`, `target_tags`

**Inside `members[]`** `character_id`, `name`, `role`

**Inside `target_tags[]`** `ball_id`, `tag`

**Related names** [`tag_target`](fleet.md#command-tag_target)

## Command get_fleet_structure

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`IN_FLEET`](conditions.md#in_fleet)

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

No arguments.

**Partial result** `wings`, `offers`, `watchlist`

The fleet snapshot groups squads by wing. Offers describe available menus. A missing fleet is a separate refusal.

**Inside `wings[]`** `wing_id`, `name`, `commander_id`, `squads`

**Inside `wings[].squads[]`** `squad_id`, `name`, `commander_id`, `members`, `auto_join`

**Inside `offers`** `create_wing`, `wing_menu`, `squad_menu`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_fleet`

## Command invite_to_fleet

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`IN_FLEET`](conditions.md#in_fleet)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |

**Return path** `issued`, `pending`, `character_id`

**Possible game errors** `already_member`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_fleet`

**Related names** [`leave_fleet`](fleet.md#command-leave_fleet) · [`respond_fleet_invite`](fleet.md#command-respond_fleet_invite)

## Command kick_fleet_member

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`IN_FLEET`](conditions.md#in_fleet)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |

**Reads for `character_id`** [`get_fleet`](fleet.md#command-get_fleet)

**Return path** `issued`, `pending`, `character_id`

**Possible game errors** `not_a_member`, `not_kicked`

**Related names** [`get_fleet`](fleet.md#command-get_fleet)

## Command leave_fleet

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`IN_FLEET`](conditions.md#in_fleet)

No arguments.

**Return path** `issued`, `pending`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_fleet`

**Related names** [`kick_fleet_member`](fleet.md#command-kick_fleet_member)

## Command list_fleet_adverts

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/adverts/*/name`, `/adverts/*/description`

No arguments.

**Return path** `adverts`

**Inside `adverts[]`** `fleet_id`, `name`, `description`, `leader_id`, `members`, `solar_system_id`, `join_needs_approval`, `open_to`

## Command list_fleet_broadcasts

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`IN_FLEET`](conditions.md#in_fleet)

**Untrusted output paths** `/broadcasts/*/char_name`, `/broadcasts/*/label`

No arguments.

**Return path** `broadcasts`

**Inside `broadcasts[]`** `name`, `char_id`, `char_name`, `solar_system_id`, `ball_id`, `label`, `time`

## Command list_fleet_join_requests

`fleet` scope · `read` effect · 10 s budget

**Declared conditions** [`IN_FLEET`](conditions.md#in_fleet), [`FLEET_BOSS`](conditions.md#fleet_boss)

**Untrusted output paths** `/requests/*/name`

No arguments.

**Return path** `requests`

**Inside `requests[]`** `character_id`, `name`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_fleet`

**Related names** [`advertise_fleet`](fleet.md#command-advertise_fleet)

## Command list_fleet_moves

`observe` scope · `read` effect · 10 s budget

**Declared conditions** [`IN_FLEET`](conditions.md#in_fleet)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |

**Reads for `character_id`** [`get_fleet`](fleet.md#command-get_fleet)

**Return path** `character_id`, `moves`

**Inside `moves[]`** `role`, `wing_id`, `squad_id`

**Possible game errors** `not_a_member`

## Command make_fleet_leader

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`IN_FLEET`](conditions.md#in_fleet), [`FLEET_BOSS`](conditions.md#fleet_boss)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |

**Reads for `character_id`** [`get_fleet`](fleet.md#command-get_fleet)

**Return path** `issued`, `pending`, `character_id`

**Possible game errors** `not_a_member`, `already_boss`, `not_offered`

**Related names** [`get_fleet`](fleet.md#command-get_fleet)

## Command move_fleet_member

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`IN_FLEET`](conditions.md#in_fleet)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |
| `role` | `str` | Required | `max_length=20` |
| `wing_id` | `int` | `0` | — |
| `squad_id` | `int` | `0` | — |

**Reads for `character_id`** [`get_fleet`](fleet.md#command-get_fleet)

**Reads for `wing_id`** [`list_fleet_moves`](fleet.md#command-list_fleet_moves)

**Reads for `squad_id`** [`list_fleet_moves`](fleet.md#command-list_fleet_moves)

**Return path** `issued`, `pending`, `character_id`, `role`

**Possible game errors** `not_a_member`, `not_offered`, `not_moved`

**Related names** [`get_fleet`](fleet.md#command-get_fleet) · [`list_fleet_moves`](fleet.md#command-list_fleet_moves)

## Command regroup_fleet

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`IN_FLEET`](conditions.md#in_fleet)

No arguments.

**Return path** `issued`, `pending`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`, `no_ship`, `not_in_fleet`

## Command remove_fleet_advert

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`IN_FLEET`](conditions.md#in_fleet)

No arguments.

**Return path** `issued`, `pending`

**Possible game errors** `no_advert`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_fleet`

## Command rename_squad

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`IN_FLEET`](conditions.md#in_fleet)

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `squad_id` | `int` | Required | — |
| `name` | `str` | Required | `max_length=100` |

**Reads for `squad_id`** [`get_fleet_structure`](fleet.md#command-get_fleet_structure)

**Partial result** `issued`, `pending`, `settled`, `wings`, `offers`, `watchlist`

The action merges its progress flags with a fresh fleet structure. Check settled before treating the refreshed roster as confirmation.

**Inside `wings[]`** `wing_id`, `name`, `commander_id`, `squads`

**Inside `wings[].squads[]`** `squad_id`, `name`, `commander_id`, `members`, `auto_join`

**Inside `offers`** `create_wing`, `wing_menu`, `squad_menu`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_fleet`

**Reason prefixes** `unknown_`

## Command rename_wing

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`IN_FLEET`](conditions.md#in_fleet)

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `wing_id` | `int` | Required | — |
| `name` | `str` | Required | `max_length=100` |

**Reads for `wing_id`** [`get_fleet_structure`](fleet.md#command-get_fleet_structure)

**Partial result** `issued`, `pending`, `settled`, `wings`, `offers`, `watchlist`

The action merges its progress flags with a fresh fleet structure. Check settled before treating the refreshed roster as confirmation.

**Inside `wings[]`** `wing_id`, `name`, `commander_id`, `squads`

**Inside `wings[].squads[]`** `squad_id`, `name`, `commander_id`, `members`, `auto_join`

**Inside `offers`** `create_wing`, `wing_menu`, `squad_menu`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_fleet`

**Reason prefixes** `unknown_`

## Command respond_fleet_invite

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`INVITE_OPEN`](conditions.md#invite_open)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `accept` | `bool` | Required | — |

**Return path** `issued`, `pending`, `accepted`

**Possible game errors** `no_invite`

**Related names** [`leave_fleet`](fleet.md#command-leave_fleet)

## Command set_auto_join_squad

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`IN_FLEET`](conditions.md#in_fleet)

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `squad_id` | `int` | Required | — |

`squad_id` — Zero means no automatic squad.

**Reads for `squad_id`** [`get_fleet_structure`](fleet.md#command-get_fleet_structure)

**Partial result** `issued`, `pending`, `settled`, `wings`, `offers`, `watchlist`

The action merges its progress flags with a fresh fleet structure. Check settled before treating the refreshed roster as confirmation.

**Inside `wings[]`** `wing_id`, `name`, `commander_id`, `squads`

**Inside `wings[].squads[]`** `squad_id`, `name`, `commander_id`, `members`, `auto_join`

**Inside `offers`** `create_wing`, `wing_menu`, `squad_menu`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_fleet`

**Reason prefixes** `unknown_`

## Command set_takes_fleet_warp

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`IN_FLEET`](conditions.md#in_fleet)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `takes` | `bool` | Required | — |

**Return path** `issued`, `pending`, `takes_fleet_warp`

## Command tag_target

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`IN_FLEET`](conditions.md#in_fleet)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `tag` | `str` | `""` | `max_length=1` |

**Reads for `ball_id`** [`list_nearby`](nav.md#command-list_nearby)

**Return path** `ball_id`, `tag`, `target_tags`

**Inside `target_tags[]`** `ball_id`, `tag`

**Possible game errors** `bad_tag`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `docked`, `no_ship`, `not_in_fleet`

**Related names** [`get_fleet`](fleet.md#command-get_fleet)

## Command warp_fleet_to

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`IN_FLEET`](conditions.md#in_fleet), [`FLEET_COMMANDER`](conditions.md#fleet_commander), [`SHIP_POWERED`](conditions.md#ship_powered), [`WARP_ALLOWED`](conditions.md#warp_allowed), [`WARP_ENGINE`](conditions.md#warp_engine), [`HAS_FUEL`](conditions.md#has_fuel), [`NOT_OVERLOADED`](conditions.md#not_overloaded), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `distance` | `float` | `0.0` | `minimum=0.0`, `maximum=100000.0` |

**Reads for `ball_id`** [`list_landmarks`](nav.md#command-list_landmarks) · [`list_nearby`](nav.md#command-list_nearby)

**Return path** `issued`, `pending`, `ball_id`, `distance`

**Possible game errors** `warping`, `unknown_object`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `beyond_target`, `distance_not_offered`, `docked`, `no_ship`, `not_in_fleet`, `too_close`

## Command warp_to_member

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`SPACE`](conditions.md#space), [`UNDOCKED`](conditions.md#undocked), [`IN_FLEET`](conditions.md#in_fleet), [`SHIP_POWERED`](conditions.md#ship_powered), [`NOT_SCRAMBLED`](conditions.md#not_scrambled), [`WARP_ALLOWED`](conditions.md#warp_allowed), [`WARP_ENGINE`](conditions.md#warp_engine), [`HAS_FUEL`](conditions.md#has_fuel), [`NOT_OVERLOADED`](conditions.md#not_overloaded), [`NOT_WARPING`](conditions.md#not_warping)

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |
| `distance` | `float` | `0.0` | `minimum=0.0`, `maximum=100000.0` |

**Reads for `character_id`** [`get_fleet`](fleet.md#command-get_fleet)

**Return path** `issued`, `pending`, `character_id`

**Possible game errors** `not_a_member`, `warping`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `distance_not_offered`, `docked`, `no_ship`, `not_in_fleet`, `too_close`

**Related names** [`approach`](nav.md#command-approach)

## Command watch_squad

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** [`IN_FLEET`](conditions.md#in_fleet)

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `squad_id` | `int` | Required | — |

**Reads for `squad_id`** [`get_fleet_structure`](fleet.md#command-get_fleet_structure)

**Partial result** `issued`, `pending`, `settled`, `wings`, `offers`, `watchlist`

The action merges its progress flags with a fresh fleet structure. Check settled before treating the refreshed roster as confirmation.

**Inside `wings[]`** `wing_id`, `name`, `commander_id`, `squads`

**Inside `wings[].squads[]`** `squad_id`, `name`, `commander_id`, `members`, `auto_join`

**Inside `offers`** `create_wing`, `wing_menu`, `squad_menu`

**[Shared helper reasons](../docs/results.md#refusal-evidence)** `not_in_fleet`

**Reason prefixes** `unknown_`

## Event fleet_broadcast

`observe` scope · `read` effect

**Untrusted output paths** `/char_name`

Includes your own broadcasts. A zero ball_id means no object was specified.

**Producer** The broadcast watcher checks the current fleet and broadcast history at 0.5 s intervals.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `name` | `str` | Required | — |
| `char_id` | `int` | Required | — |
| `char_name` | `str` | Required | — |
| `solar_system_id` | `int` | Required | — |
| `ball_id` | `int` | Required | — |

## Event fleet_invite

`observe` scope · `read` effect

**Untrusted output paths** `/inviter_name`

An invitation is waiting for a decision. The nominal window is about 30 seconds.

**Producer** The invite watcher polls the open invitation at 0.5 s intervals.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `inviter_id` | `int` | Required | — |
| `inviter_name` | `str` | Required | — |
| `expires_at` | `float` | Required | — |

## Event fleet_invite_declined

`observe` scope · `read` effect

**Untrusted output paths** `/char_name`

An outbound invitation failed. The reason distinguishes declined, expired and in_fleet. Automatic rejection can look like a decline.

**Producer** The fleet update watcher uses a local sequence and a history of up to 100 updates.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `char_id` | `int` | Required | — |
| `char_name` | `str` | Required | — |
| `reason` | `str` | Required | — |

## Event fleet_joined

`observe` scope · `read` effect

Your own fleet membership began. Refresh the roster to include existing members.

**Producer** The membership watcher compares the current fleet ID with its prior state.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `fleet_id` | `int` | Required | — |

## Event fleet_left

`observe` scope · `read` effect

Your own membership ended. The notification does not distinguish departure, removal or logout.

**Producer** The membership watcher compares the current fleet ID with its prior state.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `fleet_id` | `int` | Required | — |

## Event fleet_member_changed

`observe` scope · `read` effect

**Untrusted output paths** `/char_name`

Includes changes to your own membership. Check changed before comparing role, wing, squad or leadership.

**Producer** The fleet update watcher uses a local sequence and a history of up to 100 updates.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `char_id` | `int` | Required | — |
| `char_name` | `str` | Required | — |
| `changed` | `list[str]` | Required | — |
| `role` | `str` | Required | — |
| `old_role` | `str` | Required | — |
| `wing_id` | `int` | Required | — |
| `squad_id` | `int` | Required | — |
| `boss` | `bool` | Required | — |
| `takes_fleet_warp` | `bool` | Required | — |

## Event fleet_member_joined

`observe` scope · `read` effect

**Untrusted output paths** `/char_name`

Another member arrived. A wing or squad ID of zero can mean unassigned.

**Producer** The fleet update watcher uses a local sequence and a history of up to 100 updates.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `char_id` | `int` | Required | — |
| `char_name` | `str` | Required | — |
| `role` | `str` | Required | — |
| `wing_id` | `int` | Required | — |
| `squad_id` | `int` | Required | — |

## Event fleet_member_left

`observe` scope · `read` effect

**Untrusted output paths** `/char_name`

Another member disappeared from the roster. The reason cannot be inferred from this event.

**Producer** The fleet update watcher uses a local sequence and a history of up to 100 updates.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `char_id` | `int` | Required | — |
| `char_name` | `str` | Required | — |
