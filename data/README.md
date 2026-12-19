# Choosing the right JSON

[Build index](builds.json) · [Lookup tool](../tools/lookup.py) · [Catalog conventions](../docs/catalog.md) · [Result interpretation](../docs/results.md)

Start with `builds.json`. The `current` value identifies the latest reviewed edition in this checkout. Match your game by numeric build and [file fingerprints](../docs/builds.md). A comparison record can point to an earlier API baseline without a snapshot of its own. Companion behavior can change independently. Pin a Git commit when you need exact reproducibility, since notes on main can be corrected after a release tag.

## File map

Replace the numeric prefix with the selected edition. The static and proposed files below use 3869583. The companion observations are specific to 3856649.

| Question | File | Selection |
| --- | --- | --- |
| What inputs or payload fields exist? | [Declarations](3869583.json) | Find one entry in `entries` by both `kind` and `name`. |
| What can a command return? | [Static notes](3869583-notes.json) | `commands[name]` includes possible shapes, nested fields and refusal evidence. |
| Which checks or ID sources matter? | [Conditions](3869583-conditions.json) | Resolve each `requires` label in `conditions`. Look up `argument_reads[name]` and `argument_notes[name]` when present. |
| What triggers an event? | [Static notes](3869583-notes.json) | Read `events[name]` and, where recorded, `event_sources[name]`. |
| What might a consumer read afterward? | [Proposals](3869583-reconciliation.json) | `events[name].read` can be null. These suggestions do not establish delivery. |
| How do MCP tools accept arguments? | [Observed schemas](3856649-mcp.json) | Inspect `tools` and the pairing state. |
| What did isolated input tests return? | [Unpaired observations](3856649-unpaired.json) | Inspect `cases` with the recorded protocol and modes. This file is specific to 3856649. |

## Query one record

Run from the repository root. Output is JSON on standard output. The tool checks the snapshot digest and the build and evidence labels of the joined files. It makes no network or game calls.

```sh
python3 tools/lookup.py command get_direction
python3 tools/lookup.py --build 3847335 command take_from_container
python3 tools/lookup.py event fleet_broadcast
python3 tools/lookup.py command fleet_broadcast
python3 tools/lookup.py list --kind command --scope observe --effect read
```

A lookup returns `build`, repository-relative `sources` and `static`. For a command, inspect `static.declaration.fields` for arguments and `static.notes` for possible results. For example, `get_direction` needs `ball_id`. Its `static.argument_reads.ball_id` suggests `list_nearby`. Check that read separately and verify the ID still identifies the intended object.

When multiple `static.notes.key_sets` are listed, `static.key_set_summary.common` contains their intersection and `varying` contains the other listed keys. Preserve the original combinations and handle `conditional_keys` separately. The optional `static.notes.delegated_game_errors` maps a subset of `game_errors` to `validation_raises` or `caller_raises`. See [refusal evidence](../docs/results.md#refusal-evidence). Older editions can omit this annotation.

For an event, `static.notes` is a trigger summary. A null `static.producer` means the review did not find a source. An absent property means that edition did not record producer evidence. The separate `proposed` object describes a possible follow-up. Interpret Markdown links embedded in notes relative to their source file.

The list command intersects any supplied kind, group, scope and effect filters. An empty list is valid. For build 3856649, the observer filter above returns 103 declared reads. The [observed session](../docs/observer-3856649.md#catalog-and-permissions) exposed 102 of them and marked 95 available. A static filter cannot authorize a live call. An unknown name, wrong kind, unavailable edition or failed validation exits with status 2 and a diagnostic on standard error. No edition fallback occurs. Omitting `--build` selects `current`.

The lookup cannot tell which commands a player can see or run. For observed field counts and exceptions, see the [3856649 observer sweep](../docs/observer-3856649.md#extended-read-only-sweep).

## Local RPC

[3869583-rpc.json](3869583-rpc.json) describes the [game-side contract](../docs/rpc.md). Select methods by exact name. Required and optional refer to params. Result arrays describe successful keys, with null for command-specific shapes. Objects list nested fields. States map successful inputs to the next state, excluding failures and disconnects. Numeric error codes are string keys. This supplement is specific to 3869583.

[3869583-rpc.schema.json](3869583-rpc.schema.json) describes canonical frame bodies and method results. Regenerate it with `python3 tools/reference.py` after reviewing the RPC table, command snapshot and type projection in `tools/rpc_schema.py`. See [schema limits](../docs/rpc.md#validate-a-decoded-message).

[3869583-rpc-examples.json](3869583-rpc-examples.json) contains five [synthetic sessions](../docs/direct-client.md). In each step use the value of send or receive as the frame body. An array is one batch frame. The version_error request is intentionally incompatible. The placeholders cannot authenticate. The abbreviated command results illustrate selected fields only.
