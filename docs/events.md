# Events and resynchronization

[Home](../README.md) · [Event directory](../reference/README.md) · [Transport](transport.md)

For cast telemetry, see [cast results](changes-3856649.md#cast-results) before interpreting an arrival as a successful landing.

Use the [event checks](../reference/reconciliation.md) for candidate follow-up reads and [freshness guide](freshness.md) for late replies.

A subscription reports changes. Start with a snapshot too. The nearby watcher can silently initialize its list when you enter space or a new system.

## Example — maintain a nearby list

1. Subscribe to [object_added](../reference/nav.md#event-object_added) and [object_removed](../reference/nav.md#event-object_removed). Verify the names acknowledged by the client. Buffer arrivals while reading the baseline.
2. Fetch `list_nearby`. Keep track of filters, radius and `truncated`. An incomplete result cannot prove an object is absent.
3. Match by `ball_id` within this session and system. Apply buffered changes, then recheck the snapshot. The first read and the event stream have no verified atomic boundary.
4. Reconcile periodically. The watcher can cover a different area from a filtered snapshot. Removal tells you that an object left the observed set. It does not establish destruction.
5. On disconnect, ship or system change, invalidate the old list. Subscribe again and take a new snapshot. No replay cursor has been verified.

Asteroids are omitted from nearby additions. To inspect them separately, try the following arguments for `list_nearby` after confirming the live schema.

```json
{"category_ids":[25],"distance":50000}
```

Unresolved objects may appear later. An `item_id` of zero can indicate a withheld ID. Never merge all such contacts into one record.

See [connection health](health.md) when only one stream goes quiet. Check [runtime metadata](decoding.md) before rejecting extra payload fields.

## Producer coverage and cast history

A static review of 3869583 found watcher or emitter references for 43 of the 44 declared event names. Each [event entry](../reference/README.md) describes its producer where identified. Intervals are local scheduling settings. Busy ticks, availability and transport can change actual timing. The remaining [chat_message](../reference/chat.md#event-chat_message) has a payload and scope declaration. We found no direct publisher for that name in the reviewed client modules. Across the four reviewed Windows builds (3847335, 3849587, 3856649 and 3869583), only the declaration module contained the exact identifier in the searched Python metadata. The companion executables contained no plain ASCII or UTF-16LE match. Dynamic names, encoded strings and external producers remain possible. A subscription acknowledgement cannot establish delivery.

The [cast_arrived](../reference/nav.md#event-cast_arrived) watcher and [get_cast_status](../reference/nav.md#command-get_cast_status) both read a local listener. The client registers the listener on first access. It retains up to ten reports and assigns an internal sequence number. The periodic watcher takes entries newer than its last sequence and resets its comparison if the latest sequence goes backwards. Status exposes only the latest report, or null.

The emitted payload omits that sequence. There is no client-supplied cast ID in these fields. The ten-entry buffer does not promise replay to a new subscriber. Reports can predate a subscription, a long gap can exceed the buffer, and identical landing fields can describe separate casts. Keep status and events as separate observations.

## Reading the stream

The JSON-RPC notification method is `event`. Its params include `event`, `time` and `payload`. The timestamp comes from the publisher's wall clock. Record local monotonic receipt time separately for age and latency measurements. A companion can wrap or transform output.

| Static timing clue | Implication |
| --- | --- |
| Nearby watcher interval 0.5 s | Brief changes can be missed. |
| Flight state interval 0.25 s | Events do not form a continuous position feed. |
| Fuel check 5 s, reminder 120 s | Low threshold 20%, rearm 25%. |
| `came_to_rest` below 2 m/s after exceeding 20 m/s outside warp | A slow drift can end without a fresh notification. |

Producer histories and subscription queues are separate. For example, fleet update history holds up to 100 entries, while collisions and notifications each have a 50-entry history. An internal sequence counter does not provide a subscriber cursor.

The local implementation limits a notification to 1 MiB. Its pending queue has limits of 256 messages and 4 MiB. An overflow clears pending messages and closes the subscription. Keep the reader responsive and move expensive processing elsewhere. A silent stream alone proves neither success nor failure.
