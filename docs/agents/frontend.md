# Frontend consistency and accessibility

Use for screens, forms, optimistic updates, polling, pagination and live feeds.

## Establish who owns state

- Identify the authoritative record, its version or ordering rule and the cache key. Include the relevant identity, scope, filters, sort and pagination parameters. Clear or isolate prior data when the scope changes.
- Keep business decisions with the domain owner. Use generated API types where available and handle malformed or unexpected responses at the boundary.
- Prefer one coherent cache over copies in individual components. Merge by stable identity and freshness. A delayed response must not reverse a newer decision.
- Define reconnect, event deduplication, cursor gaps, tombstones and optimistic rollback. Bound retained history and release subscriptions when a view changes.

## Reproduce a pagination regression

Fill one page with the last row active. Receive its completion. Insert a newer row so the completed row moves off the first page. Verify it stays completed in the loaded history and polling slows when appropriate. Deliver an old response and duplicate event. Insert more than one page between refreshes and verify continuity or an explicit reload.

## Check the user journey

Use project tokens and components. Verify initial loading, empty results, partial data, failure and retry, success and pending updates. Preserve keyboard navigation, focus, accessible names, readable errors and useful layout at supported widths. Check that long labels, localization and repeated submission work.

**Evidence.** Exercise the interaction through a component or browser test. Record any browser, device or accessibility behaviour that remains unchecked.
