# Contributing a finding

The most useful first reports are small, reproducible observations. Please include the client build, platform, current game state, command or event name and what changed. Link the page you are correcting. Specify whether the result is static, observed or independently reproduced.

## Open questions

- Does discovery work at character selection, in space and after reconnecting?
- Which platforms and companion versions have been tested together?
- Which commands are hidden rather than returned as unavailable?
- Which fields are absent during a jump or while berthed?
- Does the nearby stream need a fresh snapshot after each system change?
- Do any values follow camera motion independently of ship attitude?

Public issues are searchable. Never include credentials, account or character identifiers, coordinates, chat, pairing files, private paths, raw session logs, command lines containing launch arguments, game files or proprietary code. Use fictional values. Report sensitive issues through the appropriate private support channel.

## Updating a page

Edit hand-written guides in `docs/`. For the reference, change reviewed factual metadata in `data/` and regenerate the pages. Keep old build snapshots intact when adding a newer build. Update the generator's build and count checks, guides and change history together. Record any conflicts between static and live observations.

```sh
python3 tools/reference.py
python3 tools/reference.py --check
python3 tools/test_lookup.py
python3 examples/arguments.py
python3 examples/observer.py
python3 examples/decoding.py
python3 examples/freshness.py
python3 examples/unpaired.py
python3 examples/rpc.py
git diff --check
```

Review the RPC supplement and its type projection in `tools/rpc_schema.py` before advancing the build. Check the generated schema alongside the pages. Keep historical wire snapshots intact.

Keep the [direct guide](docs/direct-client.md), build-specific RPC examples and offline checks in sync. Preserve fictional placeholders and mark negative cases. Recheck catalog fields, scopes, effects and result branches against the selected edition. Validate individual frame bodies, not the surrounding session file.

Keep the matching supplemental notes file in sync. In commands, key_sets lists direct return shapes, partial_keys lists possible fields, nested lists selected children by path, game_errors lists literal reasons and mentions links related commands. Use warning for compatibility issues. In events, summarize the trigger and any important exclusions in original language. Record producer evidence separately in `event_sources`. Null means the static review did not locate a producer. Never fill missing fields from a guess.

The matching conditions file maps declared checks to situation names. Keep argument links limited to commands classified as reads, review zero values against the current annotations and rerun the decoder if its guide examples change.

The generator uses Python 3.10+ and the standard library. No game, downloads or authentication are needed. Review the rendered diff before submitting it. Keep examples safe to read and easy to reproduce without risking a ship, spending funds or approving a transaction.

## Preserving a client edition

Read the [build identification guide](docs/builds.md). Add fingerprints and the reviewed baseline to `data/builds.json`. Set `current` only for a reviewed snapshot. Keep comparison-only builds distinct, even when their API modules match an earlier edition. Record companion observations independently. Update the build table, current links and examples, then verify from a clean checkout.

For an approved edition, a maintainer creates an annotated `client-<build>` tag at the verified commit. Keep published tags fixed. Document corrections on main and use a new suffix such as `-r2` if another archived edition is warranted.

For a result assembled by helpers, record the union in `partial_keys` and explain branch differences in `result_path`. Keep optional additions to a direct shape in `conditional_keys`. Validate each child against its parent in `nested`. Use `helper_errors` for candidate reasons from shared routines and `error_prefixes` for dynamically completed reasons. Review reachability before calling a reason specific to an operation. Rerun the template coverage check after changes.

The unpaired example checks recorded synthetic arguments and outcome labels offline. Repeating actual companion tests requires isolation from real clients, pairing material and player data. Publish no raw errors, client output or private directories.
