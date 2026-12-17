# Ghosts, the companion and Chista

[Home](../README.md) · [MCP tools](mcp.md) · [Ghost commands](../reference/ghosts.md)

**Windows evidence by build.** See the [3862672 shipmind comparison](#chista-command-access). The fleet introduction covers 3847335. The game package and companion help describe several distinct ways to interact with the same command system. No character creation, fleet launch, model execution or pairing was tested.

A [3856649 recheck](builds.md) confirmed the three executable names still have identical bytes within that build. The binary changed between builds. The earlier fleet help describes 3847335. The 3856649 checks cover the client package and offline Windows companion only.

## Four names that are easy to confuse

| Name | Evidence in this build |
| --- | --- |
| Ghost Protocol | The local game interface and bundled CLI/MCP companion. |
| Ghost | An additional pilot on the same account with its own progression, ship and cargo. Creation and program approval are separate player decisions. |
| Army of One / Swarm | Names associated with the companion's multi-character interfaces. The Windows files `armyofone.exe`, `swarm.exe` and `ghostprotocol.exe` have identical SHA-256 digests in this build. The launch name or arguments may still select different behavior. |
| Chista | The in-game shipmind. Its internal game bridge imports the client command registry and applies a separate allowlist. |

### What changed in 3856649

The client-side fleet and worker policy modules matched 3847335 after excluding bytecode headers. Separate worker control and input handling modules changed. The worker control code specifies a default window size of 1920 by 1080. Input handling now includes explicit window-close handling and checks for an open settings page. These are static observations. We did not start a fleet or a worker.

The newer cockpit help advertises a text snapshot, optional ANSI colors and a timed recording mode. A recording can contain private player data. Keep it local. The newer executable contains Pilot memory labels absent from the earlier binary. The [memory choices and key behavior](changes-3856649.md#cockpit-and-built-in-pilot) come from the release notes. We have no measured retention window or evidence of persistence across restarts.

### Discovering eligibility

[`list_ghost_starts`](../reference/ghosts.md#command-list_ghost_starts) is a read. Look for `can_create` and `why_not`, starting modes and regions, current count and daily limits. Read the limits from the current response. The entire group can be hidden when Ghost Access is unavailable.

[`create_ghost`](../reference/ghosts.md#command-create_ghost) is a character action. The preview offers `creche` and `solo`. The confirmation text describes the name as permanent. The player has up to 60 seconds to confirm, within a longer command budget. Distinguish `created`, `declined` and `no_answer`. A timeout at the transport layer is different from receiving `no_answer`. Check the roster before considering another request. Creating a Ghost does not approve a program to operate it.

### Fleet state versus game state

Companion help describes a local Windows prototype with a supervisor and workers. The approved roster can include stopped Ghosts. A listed Ghost may still need a player decision or may not be ready. The help distinguishes running clients, approved identities and a currently selected character.

- Route each read to the intended character. Keep state separate even when two characters are in the same system.
- The fleet help describes concurrent observers and a single writer per Ghost. A replacement instance needs a new claim. Never carry an old claim across a restart.
- `ghosts_wait` has a generation and cursor. A changed generation or reported gap calls for reconciliation. [Ordinary game events](events.md) have different recovery semantics.
- Task memory, procedures and peer messages are named as capabilities. A stored message is data. Neither a message nor a capability setting grants player approval.

### Chista command access

**Stillness 3862672 · static.** Chista has eleven default names, down from twelve in 3856649. Its internal tutorial reader disappeared. Ghost still declares [list_objectives](../reference/objectives.md#command-list_objectives) for external observers. This distinction matters when an external tool and the shipmind answer differently about a task.

The external catalog classifies nine as observe-scope reads. The two actions, `directional_scan` and `set_module_online`, have ship scope. The list is a default argument to an internal call path. It cannot establish which commands Chista actually uses in a given session.

| Area | Names |
| --- | --- |
| Ship and modules | `get_ship_state`, `get_vitals`, `list_modules`, `list_abilities`, `set_module_online` |
| Navigation and sensing | `list_landmarks`, `list_known_systems`, `list_overview`, `directional_scan` |
| Industry | `list_industry`, `list_recipes` |

Separate tool handlers reference ship and vitals reads, overview, known systems, industry modules and recipes. The scanner path references ability checks and directional scan. The module path references module listing and switching. These are code references only. A configured allowlist or a particular conversation may differ.

The bridge checks the allowed names and validates arguments and conditions. It rejects detached commands and commands requiring caller context. The list includes actions. External pairing scopes must be evaluated independently.

### What a shipmind remark establishes

On 3862672 a telescope hover and a deliberate tag can both start a scripted description. Passive hover checks combat and a repeat timer. A tag bypasses those two checks at entry. Other checks still apply. A cargo description can combine remembered contents with inferred transfers to the ship. Treat the remark as a lead. For a current reading, consult the appropriate permitted inventory command and check its target and availability.

These paths supply no evidence of a Ghost event, a new external command or permission to inspect shipmind memory. A location answer can set a HUD tag without an external writer.

The 3862672 package also includes a Chista model file, a local model runtime and internal perception logic that considers the camera. This does not establish an external camera-pose command. The [3856649 compact tool observation](observer-3856649.md#paired-mcp-discovery) separately describes `pilot_task`, `pilot_task_status` and `pilot_task_stop` for a built-in pilot using the program's pairing. We have not verified that this task interface and shipmind chat share a model process, conversation history or memory.
