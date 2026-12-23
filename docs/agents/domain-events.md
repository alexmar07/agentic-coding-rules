# Domain events and derived views

Use for business events, fan-out, cached read models, notifications and projections.

## Map the complete effect

List the producer, event identity, schema version, ordering key, registered consumers, derived state and user-visible views. Verify the registration in the composition root. Route calls through public contracts. Keep event payloads minimal and define how consumers read older versions.

Publish durably with the originating change. Deduplicate each intended consumer effect independently. Define a policy for late events, corrections and gaps. Capture both old and new attribution when moving an item between groups. Prevent a late update from restoring a superseded value.

## Test partial fan-out

1. Trigger a transfer that changes two group totals and a search index.
2. Stop delivery after the first consumer succeeds.
3. Replay the event, deliver an older event late and drain pending work.
4. Compare both groups, the index and affected exports with independently expected results.

When a complete rebuild exists, compare it with incremental processing. Rebuilding data must not resend user-facing notifications. Track projection lag and retain an operator-visible path for failed consumers.

**Evidence.** Confirm the declared consistency window, absence of duplicate effects and recovery of every affected consumer. See [concurrency](concurrency.md) for ownership and replay.
