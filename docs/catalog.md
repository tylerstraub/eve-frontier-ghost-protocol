# How to read the catalog

[Home](../README.md) · [All entries](../reference/README.md) · [JSON snapshot](../data/3869583.json)

The public reference is an independent interpretation of Windows client build 3869583. We inspected shipped command and event declarations, field annotations, defaults, permission metadata, validation rules and changes since [the previous snapshot](builds.md#what-we-checked). No live session supplied this snapshot. The pages omit the game's original descriptions and implementation code.

The [result notes](results.md) explain direct and partial return fields, selected nested keys and possible errors. [Supplemental JSON](../data/3869583-notes.json) is keyed by command or event name. The original declaration snapshot remains unchanged.

See the [condition index](../reference/conditions.md) for the meaning of each check and the [argument guide](availability.md) for related reads and zero values. The [condition data](../data/3869583-conditions.json) records the expected situation names, illustrative refusal reasons, argument links and notes. Source annotations supplied the read names. Their presence does not guarantee that a value is interchangeable across commands.

See [builds and coverage](builds.md) for artifact fingerprints, archived editions and open verification questions.

## Evidence levels

| Label | What it means |
| --- | --- |
| Static | Found in a specific shipped build. The feature may be unavailable. |
| Observed | A contributor reports a runtime result with build, platform and relevant game state. |
| Reproduced | A second independent check confirms the observation under documented conditions. |

All command and event declarations are **static**. Examples use invented inputs. Suggested workflows still need testing. Check the matching game version, current terms and live catalog before relying on a page.

## Reading a row

[`list_nearby`](../reference/nav.md#command-list_nearby) is in group `nav` but requires scope `observe` and declares effect `read`. It has a `SPACE` condition. Its distance argument is a floating-point number with a minimum of one metre and a default of 100,000 metres. Category filters accept unique integer lists of up to 50 elements. Omit a filter you do not need.

| Table notation | Meaning |
| --- | --- |
| Required | Supply the argument. For events, expect the payload field. |
| Omit | The internal default is null. Leave the key out. Explicit null can fail type validation. |
| `int`, `float`, `bool`, `str` | Integer, number, boolean and string. Booleans are distinct from 0 and 1. |
| `list[int]` or `list[str]` | JSON array. Length and uniqueness apply to the array. Numeric bounds or maximum string length apply to each element. |
| `or_id` | A string field can also accept an integer ID. |
| `requires` | Declared condition labels. Absence does not promise the operation will succeed. |
| `untrusted` | Paths to output that can include player-controlled data. A star indicates a collection element. |
| `wallet_when` | The live definition has a conditional wallet requirement. Check the actual condition. |
| `detached` | The reply can wait separately for a player decision. See [detached replies](transport.md#detached-replies-and-event-ordering) for the static path and limits. |
| Budget | Declared maximum duration in seconds. A timeout does not imply rollback. |

**Keep IDs exact.** The client can serialize integers beyond ±9,007,199,254,740,991 as decimal strings. Integer arguments can accept decimal strings. Preserve received strings without round-tripping through a floating-point number.

## Using the JSON snapshot

For one entry, run `python3 tools/lookup.py command list_nearby` from the repository root. See the [file map and query examples](../data/README.md) for older builds and event lookups.

The file contains `build`, `evidence` and `entries`. Key entries by **kind and name**. For example, `fleet_broadcast` appears as both a command and an event. Fields describe command inputs or event payloads. This compact index differs from a live catalog, which uses `commands` and `events` arrays with `input_schema` and `payload_schema`. Do not use the input schema to validate a command result.

This offline example prints the declared navigation reads for an observer. Run it from the repository root with Python 3.

```python
import json
from pathlib import Path

snapshot = json.loads(Path("data/3869583.json").read_text())
for entry in snapshot["entries"]:
    if (entry["kind"], entry["group"], entry["scope"], entry["effect"]) == (
        "command", "nav", "observe", "read"
    ):
        print(entry["name"])
```

When comparing a new build, first check for added or missing entries, then changes to scope, effect, required fields, defaults, ranges and untrusted paths. Verify actual availability separately. Record platform and build with every result.
