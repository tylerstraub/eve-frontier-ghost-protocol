# Five useful reads for a first observer

[Home](../README.md) · [First connection](start.md) · [Events](events.md)

Suppose you want a panel showing your ship, its attitude and a nearby landmark. Start with the following five commands. These are proposed reads for build 3847335. The response keys below are static clues, not a complete response contract.

| Read | What to check | When to pause |
| --- | --- | --- |
| [available_commands](../reference/api.md#command-available_commands) | `situation` and `commands`, including `available` and any reason | The required command is absent, refused or has changed scope or effect. |
| [get_ship_state](../reference/nav.md#command-get_ship_state) | `in_space`, `solar_system_id`, `position`, `velocity`, `speed`, `radius` and `mode_name` | No ship, a jump or a system change. Fields can vary by state. |
| [get_flight_input](../reference/nav.md#command-get_flight_input) | `forward`, `up`, `velocity`, `assisted_flight`, `suppressed` and `guided` | Input is suppressed or the ship is changing sessions. |
| [list_landmarks](../reference/nav.md#command-list_landmarks) | System ID, then a landmark's `ball_id`, `position` and `distance` | The system differs from the ship sample or is still loading. |
| [get_direction](../reference/nav.md#command-get_direction) | `direction`, `centre_distance`, surface `distance` and `angle_off_nose` | The object ID has gone stale. Refresh the landmark list. |

Try the [offline example](results.md) to see how a missing field differs from an explicit false value and how a gap invalidates a contact count.

### Example argument objects

These illustrate the command and arguments portion of a call. They omit connection details and credentials. They are not complete RPC requests.

```json
{"command":"available_commands","arguments":{"only_available":false}}
```

```json
{"command":"list_landmarks","arguments":{"kind":"planet"}}
```

```json
{"command":"get_direction","arguments":{"ball_id":12345}}
```

The ID is fictional. Use a current `ball_id` from your own result. Preserve decimal strings exactly. If a read fails, show the last sample's age and mark it stale. Avoid substituting zero for missing telemetry.

### Extending the panel

- [get_vitals](../reference/ship.md#command-get_vitals) lists clues for hull, capacitor, power, fuel and cargo. Check units and unavailable fields in game.
- [list_abilities](../reference/ship.md#command-list_abilities) relates fitted modules to available actions. A module can be present but unusable.
- [list_nearby](../reference/nav.md#command-list_nearby) and [list_overview](../reference/nav.md#command-list_overview) serve different purposes. See [space](space.md) before comparing their counts.
