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

## Reading the stream

The JSON-RPC notification method is `event`. Its params include `event`, `time` and `payload`. The timestamp comes from the publisher's wall clock. Record local monotonic receipt time separately for age and latency measurements. A companion can wrap or transform output.

| Static timing clue | Implication |
| --- | --- |
| Nearby watcher interval 0.5 s | Brief changes can be missed. |
| Flight state interval 0.25 s | Events do not form a continuous position feed. |
| Fuel check 5 s, reminder 120 s | Low threshold 20%, rearm 25%. |
| `came_to_rest` below 2 m/s after exceeding 20 m/s outside warp | A slow drift can end without a fresh notification. |

The local implementation limits a notification to 1 MiB. Its pending queue has limits of 256 messages and 4 MiB. An overflow clears pending messages and closes the subscription. Keep the reader responsive and move expensive processing elsewhere. A silent stream alone proves neither success nor failure.
