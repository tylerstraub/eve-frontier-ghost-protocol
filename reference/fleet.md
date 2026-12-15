# fleet

[Directory](README.md) · Build 3847335 · Static declarations · [How to read the tables](../docs/catalog.md)

## Command advertise_fleet

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

**Untrusted output paths** `/advert/name`, `/advert/description`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `name` | `str` | Required | `max_length=32` |
| `description` | `str` | `""` | `max_length=250` |
| `tribe` | `bool` | `true` | — |
| `public` | `bool` | `false` | — |
| `needs_approval` | `bool` | `false` | — |

**Return path** `issued`, `pending`, `advert`

## Command answer_fleet_join_request

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`, `FLEET_BOSS`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |
| `accept` | `bool` | Required | — |

**Return path** `issued`, `pending`, `character_id`, `accepted`

**Possible game errors** `unknown_request`

## Command apply_to_fleet

`fleet` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `fleet_id` | `int` | Required | — |

**Return path** `issued`, `pending`, `fleet_id`

**Possible game errors** `in_fleet`

**Related names** [`leave_fleet`](fleet.md#command-leave_fleet) · [`respond_fleet_invite`](fleet.md#command-respond_fleet_invite)

## Command clear_watchlist

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

No arguments.

**Partial result** `issued`, `pending`, `settled`

## Command create_fleet

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `NOT_IN_FLEET`

No arguments.

**Return path** `issued`, `pending`, `fleet_id`

**Possible game errors** `in_fleet`

**Related names** [`get_fleet`](fleet.md#command-get_fleet)

## Command create_squad

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `wing_id` | `int` | Required | — |

**Partial result** `issued`, `pending`, `settled`

## Command create_wing

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

No arguments.

**Partial result** `issued`, `pending`, `settled`

## Command delete_squad

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `squad_id` | `int` | Required | — |

**Partial result** `issued`, `pending`, `settled`

## Command delete_wing

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `wing_id` | `int` | Required | — |

**Partial result** `issued`, `pending`, `settled`

## Command fleet_broadcast

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `kind` | `str` | Required | — |
| `ball_id` | `int` | `0` | — |
| `solar_system_id` | `int` | `0` | — |

**Return path** `issued`, `pending`, `kind`, `sent`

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

**Declared conditions** `IN_FLEET`

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

No arguments.

**Partial result** `wings`, `offers`, `watchlist`

**Inside `wings[]`** `wing_id`, `name`, `commander_id`, `squads`

**Inside `wings[].squads[]`** `squad_id`, `name`, `commander_id`, `members`, `auto_join`

## Command invite_to_fleet

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |

**Return path** `issued`, `pending`, `character_id`

**Possible game errors** `already_member`

**Related names** [`leave_fleet`](fleet.md#command-leave_fleet) · [`respond_fleet_invite`](fleet.md#command-respond_fleet_invite)

## Command kick_fleet_member

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |

**Return path** `issued`, `pending`, `character_id`

**Possible game errors** `not_a_member`, `not_kicked`

**Related names** [`get_fleet`](fleet.md#command-get_fleet)

## Command leave_fleet

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

No arguments.

**Return path** `issued`, `pending`

**Related names** [`kick_fleet_member`](fleet.md#command-kick_fleet_member)

## Command list_fleet_adverts

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/adverts/*/name`, `/adverts/*/description`

No arguments.

**Return path** `adverts`

## Command list_fleet_broadcasts

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `IN_FLEET`

**Untrusted output paths** `/broadcasts/*/char_name`, `/broadcasts/*/label`

No arguments.

**Return path** `broadcasts`

## Command list_fleet_join_requests

`fleet` scope · `read` effect · 10 s budget

**Declared conditions** `IN_FLEET`, `FLEET_BOSS`

**Untrusted output paths** `/requests/*/name`

No arguments.

**Return path** `requests`

**Related names** [`advertise_fleet`](fleet.md#command-advertise_fleet)

## Command list_fleet_moves

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `IN_FLEET`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |

**Return path** `character_id`, `moves`

**Possible game errors** `not_a_member`

## Command make_fleet_leader

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`, `FLEET_BOSS`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |

**Return path** `issued`, `pending`, `character_id`

**Possible game errors** `not_a_member`, `already_boss`, `not_offered`

**Related names** [`get_fleet`](fleet.md#command-get_fleet)

## Command move_fleet_member

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |
| `role` | `str` | Required | `max_length=20` |
| `wing_id` | `int` | `0` | — |
| `squad_id` | `int` | `0` | — |

**Return path** `issued`, `pending`, `character_id`, `role`

**Possible game errors** `not_a_member`, `not_offered`, `not_moved`

**Related names** [`get_fleet`](fleet.md#command-get_fleet) · [`list_fleet_moves`](fleet.md#command-list_fleet_moves)

## Command regroup_fleet

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `IN_FLEET`

No arguments.

**Return path** `issued`, `pending`

## Command remove_fleet_advert

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

No arguments.

**Return path** `issued`, `pending`

**Possible game errors** `no_advert`

## Command rename_squad

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `squad_id` | `int` | Required | — |
| `name` | `str` | Required | `max_length=100` |

**Partial result** `issued`, `pending`, `settled`

## Command rename_wing

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `wing_id` | `int` | Required | — |
| `name` | `str` | Required | `max_length=100` |

**Partial result** `issued`, `pending`, `settled`

## Command respond_fleet_invite

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `INVITE_OPEN`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `accept` | `bool` | Required | — |

**Return path** `issued`, `pending`, `accepted`

**Possible game errors** `no_invite`

**Related names** [`leave_fleet`](fleet.md#command-leave_fleet)

## Command set_auto_join_squad

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `squad_id` | `int` | Required | — |

**Partial result** `issued`, `pending`, `settled`

## Command set_takes_fleet_warp

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `takes` | `bool` | Required | — |

**Return path** `issued`, `pending`, `takes_fleet_warp`

## Command tag_target

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `IN_FLEET`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `tag` | `str` | `""` | `max_length=1` |

**Return path** `ball_id`, `tag`, `target_tags`

**Possible game errors** `bad_tag`

**Related names** [`get_fleet`](fleet.md#command-get_fleet)

## Command warp_fleet_to

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `IN_FLEET`, `FLEET_COMMANDER`, `SHIP_POWERED`, `WARP_ALLOWED`, `WARP_ENGINE`, `HAS_FUEL`, `NOT_OVERLOADED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `distance` | `float` | `0.0` | `minimum=0.0`, `maximum=100000.0` |

**Return path** `issued`, `pending`, `ball_id`, `distance`

**Possible game errors** `warping`, `unknown_object`

## Command warp_to_member

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `IN_FLEET`, `SHIP_POWERED`, `NOT_SCRAMBLED`, `WARP_ALLOWED`, `WARP_ENGINE`, `HAS_FUEL`, `NOT_OVERLOADED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |
| `distance` | `float` | `0.0` | `minimum=0.0`, `maximum=100000.0` |

**Return path** `issued`, `pending`, `character_id`

**Possible game errors** `not_a_member`, `warping`

**Related names** [`approach`](nav.md#command-approach)

## Command watch_squad

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `squad_id` | `int` | Required | — |

**Partial result** `issued`, `pending`, `settled`

## Event fleet_broadcast

`observe` scope · `read` effect

**Untrusted output paths** `/char_name`

Includes your own broadcasts. A zero ball_id means no object was specified.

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

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `inviter_id` | `int` | Required | — |
| `inviter_name` | `str` | Required | — |
| `expires_at` | `float` | Required | — |

## Event fleet_invite_declined

`observe` scope · `read` effect

**Untrusted output paths** `/char_name`

An outbound invitation failed. The reason distinguishes declined, expired and in_fleet. Automatic rejection can look like a decline.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `char_id` | `int` | Required | — |
| `char_name` | `str` | Required | — |
| `reason` | `str` | Required | — |

## Event fleet_joined

`observe` scope · `read` effect

Your own fleet membership began. Refresh the roster to include existing members.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `fleet_id` | `int` | Required | — |

## Event fleet_left

`observe` scope · `read` effect

Your own membership ended. The notification does not distinguish departure, removal or logout.

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `fleet_id` | `int` | Required | — |

## Event fleet_member_changed

`observe` scope · `read` effect

**Untrusted output paths** `/char_name`

Includes changes to your own membership. Check changed before comparing role, wing, squad or leadership.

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

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `char_id` | `int` | Required | — |
| `char_name` | `str` | Required | — |
