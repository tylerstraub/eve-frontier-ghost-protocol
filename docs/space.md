# Coordinates, distances and visibility

[Home](../README.md) · [Navigation reference](../reference/nav.md) · [Observer example](observer.md)

## Which list should I use?

| Question | Query | Caveat |
| --- | --- | --- |
| What is nearby? | `list_nearby` | Default radius 100,000 m. Filters apply before the 100-object cap. Check `truncated`. |
| What would qualify for a HUD label? | `list_overview` | Searches around the ship in all directions. Page with `limit` and `offset`. Default 25, maximum 500. |
| Where is a known landmark? | `list_landmarks` | Gives system context and positions in metres. Wait for the system to load. |
| Which direction is one particular object? | `get_direction` | Requires its current `ball_id`. |
| What might obstruct a path? | `look_around` | Six directions by default, 26 with diagonals. Default reach 5 km, maximum 50 km. Collision geometry cannot establish screen visibility. |

For geometry, `list_collision_objects` helps narrow the selection before `get_collision_shapes`. Area queries reach up to 20 km. The latter defaults to 8,000 triangles with a 15,000 limit. For a truncated single-object result use `next_skip_triangles` as the next `skip_triangles`. The client describes minimum intervals of two seconds for area reads and half a second for a single object. Respect a returned `wait_s`.

For coordinate frames, shape formats and continuation rules, see [interpreting collision geometry](geometry.md).

## A worked bearing

Suppose a ship is at (100, 50, 200) metres and a landmark is at (400, 50, 600). The displacement is (300, 0, 400). The centre distance is 500 metres and the unit direction is (0.6, 0, 0.8).

For displacement (x, y, z) of length L, the overview uses these angles in degrees.

- Azimuth = atan2(z, x), about 53.13° here.
- Elevation = asin(clamp(y / L, −1, 1)), zero here.

A zero-length displacement is a special case. The overview returns two zeros. A bearing from coincident points has no useful direction.

`get_direction` supplies the world unit direction and its projections on ship forward, right and up. The declared right vector corresponds to forward × up. The angle off the nose comes from the forward projection. Verify handedness with a fixed landmark before using the signs.

To estimate a target centre, add `direction × centre_distance` to the ship position. Substituting `distance` uses the surface gap and can shift the answer significantly for large objects. Sequential reads can disagree if either object moved.

## Does this tell me where the camera points?

No independent camera pose has been verified. `get_view` describes a UI view and tab. An overview angle comes from world positions, while a ship-relative angle changes when the ship turns. Neither establishes a camera projection.

To test this, hold the ship stationary, choose a fixed landmark and record the bearings. Orbit only the camera and return it to the starting view. Compare position, forward, up and bearings at each stop. Discard the test if the ship turned. Report the build and which values moved, without sharing your location.
