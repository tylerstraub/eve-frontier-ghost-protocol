# Where do I get that ID?

[Read lookup map](../reference/reads.md) · [Reverse index](../reference/consumers.md) · [Permissions](permissions.md)

**Static analysis of Stillness 3856649.** These are candidate lookups for manual review. No live call or returned ID was used.

If you know the read you want, find it in the **lookup map**. If you already have a result, the **reverse index** shows which commands mention that read in their argument documentation. Check the effect column before following a link. Of 52 commands that mention [list_nearby](../reference/consumers.md#list_nearby), 15 declare read, 29 act and 8 value.

## Three examples

### I want a bearing to a nearby object

[Get direction](../reference/nav.md#command-get_direction) takes a required `ball_id`. The [nearby list](../reference/nav.md#command-list_nearby) includes both `objects[].ball_id` and `objects[].item_id`. Choose the former. Both reads require `SPACE`. Keep the selection within the same system and session. If the object disappears, mark the bearing stale. A different object with the same display name is a poor substitute.

### I want to preview a recipe

This is the only read at depth two in this build. Its two required arguments have different sources.

1. [List industry modules](../reference/industry.md#command-list_industry) and check `modules[].module_id` for the selected module.
2. [List recipes](../reference/industry.md#command-list_recipes) for that module. The optional `recipe_id` defaults to zero here, which requests a list. Verify the returned module and inspect `recipes[].recipe_id`. A specific recipe request can also include stack details under its input rows.
3. [Preview the recipe](../reference/industry.md#command-preview_recipe) with the same module and a specific recipe ID. The preview requires both IDs. Check the separate preview availability condition. For a one-run estimate, specify `runs` as 1. Zero selects a context-dependent default. Verify the resulting run count.

A batch cannot fill later arguments from earlier replies. Wait for each missing identifier. Stop at the preview.

### I want a fuel reading for a structure

[Get node fuel](../reference/build.md#command-get_node_fuel) points to [my structures](../reference/build.md#command-list_my_structures) for `item_id`. Confirm the ID in the live entry. A structure can exist without being a network node. Handle `not_a_network_node` separately from `no_reading`. Neither means the tank is empty.

## What the map can establish

Of **105 reads**, 73 have no required arguments. Of those, 71 use observe, one needs fleet and one needs wallet. Among the 71, 40 have no declared conditions. **14 of those 40** have recorded game errors. Including [shared helper reasons](results.md#refusal-evidence) raises that count to 19. For example, [get_dock_services](../reference/cargo.md#command-get_dock_services) can return `not_docked`. Absence of an error in the notes gives no guarantee either.

The other **32 reads** require inputs. To reproduce the grouping, start with reads whose fields all have defaults, including those with no fields. Then assign one level at a time. For each required argument, look for at least one referenced read already assigned to an earlier level. Only assign the command once every required argument has a candidate.

- **29** have a candidate for every required field in the starting set.
- **1** needs the next level, as shown in the recipe example.
- **2** have no complete path in the annotations. These are `find_character.name` and `build_move_call.target`. The map leaves these inputs unresolved.

The [source annotations](../data/3856649-conditions.json) connect 241 distinct command arguments to 53 reads through 251 mentions. Some arguments mention multiple reads. The reverse index includes optional arguments and counts each consuming command once per source. The depth calculation ignores optional arguments.

Depth measures the documentation links only. A reference can explain units or context. It cannot prove that a result has the right field, a valid target exists or a command is enabled. For example, [list_hardpoints](../reference/ship.md#command-list_hardpoints) has an argument link to cargo and a constant refusal in this build. Always check [current availability](availability.md) and review the exact result before using an ID.
