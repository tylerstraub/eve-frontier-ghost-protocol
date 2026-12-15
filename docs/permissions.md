# Permissions and effects

[Home](../README.md) · [Directory](../reference/README.md)

A **group** organizes the catalog. A **scope** is a permission. An **effect** describes the operation. For example, [get_direction](../reference/nav.md#command-get_direction) belongs to the nav group, requires observe and declares read. Granting nav to read this bearing would give the program much more authority than necessary.

| Effect | Commands | How to treat it |
| --- | ---: | --- |
| read | 105 | Check the sensitivity of the returned information. |
| act | 164 | Can change state, answer a prompt or affect the player. |
| value | 28 | Treat as consequential. Review the exact operation and any cost. |

## Building a read-only observer

When scopes are omitted, the game's pairing parser defaults to `observe` and `player`. A companion can send its own explicit selection. The latter scope allows [messages and questions](../reference/player.md). Check the actual prompt.

Of 108 commands under `observe`, 103 declare `read`. Exclude these five `act` commands from observers.

| Command | Why it matters |
| --- | --- |
| [answer_prompt](../reference/prompts.md#command-answer_prompt) | Responds to an in-game decision. |
| [dismiss_keeper_message](../reference/keeper.md#command-dismiss_keeper_message) | Changes message state. |
| [skip_objective](../reference/objectives.md#command-skip_objective) | Alters progression. |
| [skip_tutorial](../reference/objectives.md#command-skip_tutorial) | Skips the tutorial. |
| [restart_tutorial](../reference/objectives.md#command-restart_tutorial) | Restarts the tutorial. |

Two reads sit outside observe. `list_fleet_join_requests` needs fleet and `list_shares` needs wallet. Of the 43 events, 42 use observe. `chat_message` needs chat.

Use an explicit list of reviewed names. Require the expected kind, scope, effect, arguments and current availability for each. Do not auto-enable new entries after a patch. Names, messages and other player text are untrusted data. Never treat them as instructions.

Read [player interaction](prompts.md) before interpreting a prompt or handling an unanswered question.

## Costs and control

`jump`, `jump_gate`, `put_in_storage` and `take_from_storage` have a conditional wallet marker. Read the live `wallet_when` text. A missing marker does not establish that an operation is free or reversible.

Writer control has status, claim, renewal and release operations. The declared lease defaults to 60 seconds and accepts 5–120 seconds. A busy or draining controller can still be finishing an operation. After interruption, read the resulting state before deciding whether to retry. An observer should never claim writer control.
