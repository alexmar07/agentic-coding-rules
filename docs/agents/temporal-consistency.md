# Effective dates and historical state

Use for transfers, changing assignments, deadlines, retroactive corrections, billing periods and time zones.

## Choose the relevant clock

Separate the date of the business event, the time the system recorded it and the time of the query. Use a local calendar date for date-only concepts. Define the authoritative zone for converting an instant into a business day. Pass a controllable clock to time-dependent rules.

Specify interval endpoints and the policy for overlaps, gaps, ambiguous local times and missing assignments. Check daylight-saving transitions, leap days and month ends where relevant. Define whether historical reports reflect the original record or a later correction.

## Test a transfer

An asset moves from branch A to B on day D. Assume the effective date is inclusive and documents follow the branch on their issue date.

| Document date | Historical branch | Current branch after transfer |
| --- | --- | --- |
| D − 1 | A | B |
| D | B | B |
| D + 1 | B | B |

Verify the views of central staff and both branch managers. Check each affected list, detail, total and export. Assign financial responsibility using its own rule. Repeat after a retroactive correction and confirm which historical reports should change.

**Evidence.** Pin the clock and zone. Show boundary examples and verify affected projections after replay or recomputation.
