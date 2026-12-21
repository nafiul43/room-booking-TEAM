# Cross-Unit Traceability

**Verdict: FAIL on one criterion.** AC2.2.4 is not built on PostgreSQL, and it takes FR2.2 and FR4.5 with it. Every other requirement and criterion is built or marked N/A with a reason.

## Uncovered

| ID | What it says | Owning Unit | Why uncovered |
|---|---|---|---|
| AC2.2.4 | The database itself refuses an overlap, on SQLite and PostgreSQL | u3-booking | Deferred: proven on SQLite (`test_bookings_db.py`); the PostgreSQL test is written (`test_bookings_postgres.py`) but has never run, since no PostgreSQL or driver is here and no plan step runs one |
| FR2.2 | No double booking | u3-booking | Rests on AC2.2.1 to AC2.2.3 (built) and AC2.2.4 (not built on PostgreSQL) |
| FR4.5 | The database enforces no-overlap | u3-booking | Rests on AC2.2.4 |

## Coverage by Unit

| Unit | IDs built | File that builds or tests them |
|---|---|---|
| u1-skeleton | AC4.2.1, AC4.2.2, NFR2.1 to NFR2.4, NFR4.3 to NFR4.7, NFR6.1 to NFR6.3 | `frontend/src/ApiBadge.jsx`, `backend/roombooker/api.py`, `backend/tests/` |
| u2-rooms | AC1.1.1 to AC1.2.2, AC4.1.1, AC4.1.2, NFR2.5 to NFR2.7, NFR4.8, NFR4.10, NFR6.4, NFR6.5 | `backend/tests/test_rooms_api.py`, `frontend/src/RoomForm.jsx`, `RoomList.jsx`, `api.js`, `NameField.jsx` |
| u3-booking | AC2.1.1 to AC2.1.5, AC2.2.1 to AC2.2.3, NFR1.1 to NFR1.6, NFR2.8 to NFR2.11, NFR3.1, NFR4.11, NFR6.6 | `backend/tests/test_bookings_api.py`, `test_bookings_db.py`, `frontend/src/BookingForm.jsx` |
| u4-my-bookings | AC1.3.1 to AC1.3.3, AC3.1.1 to AC3.2.3, NFR1.7 to NFR1.10, NFR2.12 to NFR2.16, NFR4.12, NFR6.7 | `backend/tests/test_my_bookings_api.py`, `test_my_bookings_db.py`, `frontend/src/MyBookingsSection.test.jsx` |

## Handed off or not planned

- AC5.1.1 to AC5.2.2 (FR5.1, FR5.2): stretch goals, not planned, marked N/A by units-generation.
- NFR5 (Docker Compose and CI): Operation phase, N/A in every Unit.
- No criterion was handed from one Unit to another with no Unit building it.

## Sources

- `code-summary.md` and `code-generation-plan.md` of each Unit (code-generation): what each Unit built
- `unit-test-instructions.md` of each Unit: how it was checked
- the output of `aidlc engine sensor-traceability --stage build-and-test`

## Assumptions & Open Questions

- [open] AC2.2.4 on PostgreSQL needs an owner: a CI PostgreSQL service in Operation, or an accepted gap.
