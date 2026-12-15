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

## Command answer_fleet_join_request

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`, `FLEET_BOSS`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |
| `accept` | `bool` | Required | — |

## Command apply_to_fleet

`fleet` scope · `act` effect · 10 s budget

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `fleet_id` | `int` | Required | — |

## Command clear_watchlist

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

No arguments.

## Command create_fleet

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `NOT_IN_FLEET`

No arguments.

## Command create_squad

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `wing_id` | `int` | Required | — |

## Command create_wing

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

No arguments.

## Command delete_squad

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `squad_id` | `int` | Required | — |

## Command delete_wing

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `wing_id` | `int` | Required | — |

## Command fleet_broadcast

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `kind` | `str` | Required | — |
| `ball_id` | `int` | `0` | — |
| `solar_system_id` | `int` | `0` | — |

## Command get_fleet

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/members/*/name`

No arguments.

## Command get_fleet_structure

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `IN_FLEET`

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

No arguments.

## Command invite_to_fleet

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |

## Command kick_fleet_member

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |

## Command leave_fleet

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

No arguments.

## Command list_fleet_adverts

`observe` scope · `read` effect · 10 s budget

**Untrusted output paths** `/adverts/*/name`, `/adverts/*/description`

No arguments.

## Command list_fleet_broadcasts

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `IN_FLEET`

**Untrusted output paths** `/broadcasts/*/char_name`, `/broadcasts/*/label`

No arguments.

## Command list_fleet_join_requests

`fleet` scope · `read` effect · 10 s budget

**Declared conditions** `IN_FLEET`, `FLEET_BOSS`

**Untrusted output paths** `/requests/*/name`

No arguments.

## Command list_fleet_moves

`observe` scope · `read` effect · 10 s budget

**Declared conditions** `IN_FLEET`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |

## Command make_fleet_leader

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`, `FLEET_BOSS`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |

## Command move_fleet_member

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |
| `role` | `str` | Required | `max_length=20` |
| `wing_id` | `int` | `0` | — |
| `squad_id` | `int` | `0` | — |

## Command regroup_fleet

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `IN_FLEET`

No arguments.

## Command remove_fleet_advert

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

No arguments.

## Command rename_squad

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `squad_id` | `int` | Required | — |
| `name` | `str` | Required | `max_length=100` |

## Command rename_wing

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `wing_id` | `int` | Required | — |
| `name` | `str` | Required | `max_length=100` |

## Command respond_fleet_invite

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `INVITE_OPEN`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `accept` | `bool` | Required | — |

## Command set_auto_join_squad

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `squad_id` | `int` | Required | — |

## Command set_takes_fleet_warp

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `takes` | `bool` | Required | — |

## Command tag_target

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `IN_FLEET`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `tag` | `str` | `""` | `max_length=1` |

## Command warp_fleet_to

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `IN_FLEET`, `FLEET_COMMANDER`, `SHIP_POWERED`, `WARP_ALLOWED`, `WARP_ENGINE`, `HAS_FUEL`, `NOT_OVERLOADED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `ball_id` | `int` | Required | — |
| `distance` | `float` | `0.0` | `minimum=0.0`, `maximum=100000.0` |

## Command warp_to_member

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `SPACE`, `UNDOCKED`, `IN_FLEET`, `SHIP_POWERED`, `NOT_SCRAMBLED`, `WARP_ALLOWED`, `WARP_ENGINE`, `HAS_FUEL`, `NOT_OVERLOADED`, `NOT_WARPING`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `character_id` | `int` | Required | — |
| `distance` | `float` | `0.0` | `minimum=0.0`, `maximum=100000.0` |

## Command watch_squad

`fleet` scope · `act` effect · 10 s budget

**Declared conditions** `IN_FLEET`

**Untrusted output paths** `/wings/*/name`, `/wings/*/squads/*/name`

| Argument | Type | Required or default | Constraints |
|---|---|---|---|
| `squad_id` | `int` | Required | — |

## Event fleet_broadcast

`observe` scope · `read` effect

**Untrusted output paths** `/char_name`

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

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `inviter_id` | `int` | Required | — |
| `inviter_name` | `str` | Required | — |
| `expires_at` | `float` | Required | — |

## Event fleet_invite_declined

`observe` scope · `read` effect

**Untrusted output paths** `/char_name`

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `char_id` | `int` | Required | — |
| `char_name` | `str` | Required | — |
| `reason` | `str` | Required | — |

## Event fleet_joined

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `fleet_id` | `int` | Required | — |

## Event fleet_left

`observe` scope · `read` effect

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `fleet_id` | `int` | Required | — |

## Event fleet_member_changed

`observe` scope · `read` effect

**Untrusted output paths** `/char_name`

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

| Payload field | Type | Required or default | Constraints |
|---|---|---|---|
| `char_id` | `int` | Required | — |
| `char_name` | `str` | Required | — |
