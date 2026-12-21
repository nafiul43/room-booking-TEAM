# Reliability Requirements: u3-booking

No availability target is set. What matters is that two people never hold the same room at the same time, and that a failure is told honestly.

| ID | Requirement | Source |
|---|---|---|
| NFR1.1 | The database itself refuses a second hold on any half-hour of a room (unique room and half-hour, BR3.8). A test inserts overlapping slot rows straight into the database and expects the second to fail; it runs on SQLite here. | NFR1, AC2.2.4 |
| NFR1.2 | Two overlapping booking requests sent at the same moment save exactly one and answer the other 409. A test runs two requests in parallel against a file database and checks one 201 and one 409. | NFR1, BR3.8, BR3.9 |
| NFR1.3 | A booking and its slot rows are saved in one step: when the step is refused nothing of it stays (no booking row without slots, no slots without a booking). A test checks the tables after a refused overlap. | BR3.8 |
| NFR1.4 | Slot rows go with their booking (ON DELETE CASCADE, SQLite foreign keys on for every connection). A test deletes a booking and books the same half-hours again. | BR3.12 |
| NFR1.5 | When another booking is being saved, a booking waits up to 5 seconds for it. If it still cannot be saved the API answers 503 with `{"detail": "The system is busy. Please try again."}` and nothing is saved. A test holds a write open from a second connection with a short wait and expects 503. | [Q1] = A |
| NFR6.6 | The booking and slot tables are created by the same start-up step as the Room table (create only if missing) and use plain SQL that SQLite runs now and PostgreSQL must run in the deploy. It is tested on SQLite here. The PostgreSQL run is NOT met in this Unit: see the open items. | NFR6, Q2 of the functional design |
| NFR4.11 | The Book a room section shows its loading, no-rooms, weekend, submitting, success, conflict and rejected states, and a refused request keeps the picked values. A frontend test covers each state. | BR3.11 |

Backup, recovery and fault tolerance beyond the above: not required.

## Sources

- requirements.md (requirements-analysis): NFR1, NFR4, NFR6
- `rules.md` and `functional-spec.md` of this Unit (functional-design): BR3.8, BR3.9, BR3.11, BR3.12
- contract-summary.md (contract-design): `POST /api/v1/bookings`
- [Q1] in nfr-requirements-questions.md

## Assumptions & Open Questions

- [open] NOT MET against Bolt 3's Definition of Done: the PostgreSQL overlap proof has no place where it runs (no driver installed here, CI names no PostgreSQL service). The person must add it to Operation or accept the gap.
- [assumption] To make the 5 second wait apply on SQLite, the booking step takes the write lock at its start (BEGIN IMMEDIATE), and the wait is a setting the test can shorten.
- [assumption] NFR1.6 is a design fact (at most 20 slot rows per booking), kept as a note and checked by the BR3.4 and BR3.5 tests, not a separate test.
- [open] The 503 answer is added to `POST /api/v1/bookings` as an additive change to the contract; this Unit's Code Generation updates contract-summary.md to list it.
