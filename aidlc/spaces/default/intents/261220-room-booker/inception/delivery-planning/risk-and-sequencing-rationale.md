# Risk and Sequencing Rationale

A Bolt is one build pass over a piece of the work, ending in something that runs. A walking skeleton is the smallest working slice that runs from the page to the database code and proves the whole thing hangs together.

## Order

u1-skeleton, u2-rooms, u3-booking, u4-my-bookings. This is the only order the dependency chain allows, so the order is not a trade between value and risk: each Unit needs the one before it. Rooms must exist before they can be booked, and bookings must exist before they can be listed, cancelled or cancelled by removing a room. No deviation from topological order was made.

## Heuristic

Walking-skeleton-first (the team's stated practice), with a risk-first emphasis inside the allowed order. A formal scoring model such as WSJF (value and urgency against size) was not used because there is nothing to rank: the chain fixes the order and every Bolt is needed for the in-scope list.

## Risks and where they are proven

| Risk | Bolt that proves it | How |
|---|---|---|
| The tools and the three blocks do not wire together (proxy, test tools, build) | 1 | Walking skeleton and `make verify` from a clean checkout |
| The no-overlap rule fails in the database, on one of the two databases, or under simultaneous requests (the biggest worry [Q2]) | 3 | Test first; an overlapping insert is rejected by the database itself on SQLite and PostgreSQL; two simultaneous requests save exactly one |
| Time rules are wrong at the edges (08:00 start, 18:00 end, half hours, weekends, past starts) | 3 | One test per rule, including the boundary cases in the stories |
| Removing a room loses history or leaves future bookings | 4 | Tests for future bookings cancelled and past ones kept |
| The remove confirmation count is stale | 4 | Open item: whether the page refreshes the count when the dialog opens (carried from the contract review) |

The no-overlap rule is third because it needs rooms from Bolt 2. Putting the database rule's test first in Bolt 3 is how the plan treats it early.

## Open review findings carried into Construction

These advisory findings were accepted at earlier gates and should be settled in Functional Design: who enforces unique room names (a Store constraint), whether cancel deletes or marks a booking, which bookings the list returns, and the per-database no-overlap mechanism (SQLite has no exclusion constraint).

## Sources

- unit-of-work-dependency.md (units-generation), contract-summary.md (contract-design), components.md and decisions.md (domain-design)
- team-practices.md (practices-discovery)
- [Q1] and [Q2] answers in delivery-planning-questions.md

## Assumptions & Open Questions

None.
