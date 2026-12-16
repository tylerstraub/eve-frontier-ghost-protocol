# Interpreting collision geometry

[Coordinates](space.md) · [Collision objects](../reference/nav.md#command-list_collision_objects) · [Shape fields](../reference/nav.md#command-get_collision_shapes)

**Static evidence · 3856649.** Use [look_around](../reference/nav.md#command-look_around) for a small number of clearance questions. A zero-width query is a line. A wide query can report contact earlier or later than expected. A nearby object's surface distance can be zero while the walls of the surrounding structure are still metres away.

## Frames and units

The shape description puts the origin at the ship's centre and uses world axes in whole metres. A ship turn alone should not require rotating those coordinates again. For a point `p` and ship position `s` from the same instant, estimate the world point as `s + p`. Treat a moving ship or object as a source of error across pages.

| Field | Interpretation |
| --- | --- |
| `spheres` | Four values per sphere, the centre offset x, y, z followed by radius. |
| `boxes` | A centre and three oriented half-axis vectors. The eight corners are the centre plus all sign combinations of the three vectors. |
| `faces` | Each group of points describes a **solid convex piece**. Interpreting each group as one flat polygon loses volume. |
| `pieces` and `pieces_sent` | Available and returned mesh-piece counts. Spheres and boxes are separate. |

For example, a fictional box with centre (10, 0, 0) and half-axes (2, 0, 0), (0, 3, 0), (0, 0, 4) spans x = 8 to 12, y = −3 to 3 and z = −4 to 4. Doubling the half-axes again when computing corners would overestimate its size.

## Paging one object

1. Start with the object list. Pick a current `ball_id` and verify that the system and ship are stable.
2. Read the first page. Preserve spheres and boxes from this page. The client describes them as first-page only.
3. If `truncated` is true, use the supplied `next_skip_triangles` as the next `skip_triangles`. Stop on a missing or non-advancing cursor. A budget counts corners minus two per mesh piece. Counting the returned arrays yourself can skip data.
4. Combine pieces only while the object and reference frame remain consistent. Discard partial geometry after a jump, identity change or uncertain gap. Check the final counts before interpreting clear space.

The game describes minimum intervals of 0.5 seconds for a single object and 2 seconds for an area. Honor any longer wait returned by the client. This geometry describes collision shapes. Rendering, line of sight and screen projection need their own checks.
