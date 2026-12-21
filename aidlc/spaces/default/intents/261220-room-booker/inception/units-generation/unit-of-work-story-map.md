# Unit Story Map

| Story | Unit | Directory | Note |
|---|---|---|---|
| US1.1 | U2 | u2-rooms | create a room |
| US1.2 | U2 | u2-rooms | list rooms |
| US1.3 | U4 | u4-my-bookings | remove a room and cancel its future bookings; needs bookings from U3 |
| US2.1 | U3 | u3-booking | book a slot with the booking rules |
| US2.2 | U3 | u3-booking | 409 message and the database no-overlap rule |
| US3.1 | U4 | u4-my-bookings | my bookings |
| US3.2 | U4 | u4-my-bookings | cancel |
| US4.1 | U2 | u2-rooms | name field and `X-User` |
| US4.2 | U1 | u1-skeleton | API badge |
| US5.1 | none | none | Deferred: Could Have, not planned [Q2] |
| US5.2 | none | none | Deferred: Could Have, not planned [Q2] |

## Cross-cutting

- The shared error display (`detail` shown to the user) is first built in U1 for the badge, used in U2, and carries the 409 message in U3. U2 to U4 each reuse it.
- `X-User` is sent on every request from U2 onward; U3 and U4 read it for bookings.

## Implementation order within each Unit

Test first, then code, for each behaviour: Store, then Api, then WebApp.

## Screens and controls

| Screen or control | Unit |
|---|---|
| Header, API badge, skip link, section headings | U1 |
| Name field | U2 |
| Rooms list, empty state, Add room form | U2 |
| Remove button on a room, remove confirmation dialog | U4 |
| Book a room form and its states | U3 |
| My bookings table, Cancel button, cancel confirmation dialog | U4 |
| Free times and Find a room (mockups.md Section 4) | none (US5.1, US5.2 deferred) |

## Coverage verification

Every story US1.1 to US5.2 has a row. Every Unit has rows: U1 one, U2 three, U3 two, U4 three. US5.1 and US5.2 have `none` and are Deferred in the traceability.

## Sources

- stories.md (user-stories), mockups.md and interaction-spec.md (refined-mockups)
- unit-of-work.md and unit-of-work-dependency.md in this stage

## Assumptions & Open Questions

None.
