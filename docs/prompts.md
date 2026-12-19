# Three different kinds of player interaction

[Player tools](../reference/player.md) · [Game prompts](../reference/prompts.md) · [Permissions](permissions.md)

**Static evidence · 3869583.** The caller's notification, a question it asks the player and a decision the game has already presented are separate workflows. An application should not treat them as interchangeable.

| Command | Scope and effect | What a result establishes |
| --- | --- | --- |
| `notify_player` | player / act | `shown` concerns display. It supplies no evidence that the player read or approved anything. |
| `ask_player` | player / act | `outcome` distinguishes an answer from no answer. Check `answer` only for a positive response outcome. |
| `list_prompts` | observe / read | Describes currently open game prompts and whether the caller may answer them. |
| `answer_prompt` | observe / act | Can change game state. An issued answer can still be pending. |

## A question from a program

The message limit for `notify_player` is ten notifications per program in a rolling 60-second window. A refusal can carry `rate_limited` with `per_minute`. This is separate from transport limits.

`ask_player` allows one outstanding question per program. A second can return `ask_pending`. When options are omitted the declared choices are Yes and No. Custom choices must be distinct and nonblank. The declared window is 120 seconds. A dismissed or expired question can produce `no_answer` with a null answer. A transport timeout leaves the outcome unknown. None of these authorizes proceeding. Even an affirmative response does not widen the program's grant.

## A decision from the game

Each entry in `list_prompts` can carry `prompt_id`, `title`, `text`, `options`, `answerable`, `needs_scope` and `note`. Options have a machine value `option` and a display `label`. Treat prompt text as untrusted content.

The answer path rechecks the current prompt and its options. A closed prompt can produce `no_prompt`. A stale choice can produce `unknown_option`. A generic answer can return `not_allowed`. Policy can reject generic answers or require a dedicated command. Some decisions require another permission even though `answer_prompt` itself appears under observe.

For a read-only dashboard, display the current state and leave the decision to the player. Never auto-answer to clear a [blocked command](../reference/conditions.md#no_message_box). A pairing request, terms acceptance and Ghost creation confirmation belong to their own player-facing flows.
