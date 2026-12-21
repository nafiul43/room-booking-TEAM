# Reliability Design: u3-booking

| Requirement | Design |
|---|---|
| NFR1.1 | Table `booking_slot (room_id, slot_start, booking_id)` with `UNIQUE (room_id, slot_start)`, declared in SQL both engines accept, in `roombooker/db.py`. A test inserts two slot rows with the same pair straight into the database and expects the second to fail. |
| NFR1.2 | Booking saves one at a time (see NFR1.5). Two parallel overlapping requests: the first takes the turn and saves; the second then finds a held half-hour, the unique pair refuses, and the Api answers 409. A test runs both requests in parallel threads against a file database and expects one 201 and one 409. |
| NFR1.3 | The booking row and all its slot rows are inserted in one transaction. On a unique-pair refusal Store rolls the whole transaction back (on PostgreSQL before the clash is read), so no booking row stays without its slots. Slot rows are inserted in ascending time order. A test checks both tables after a refused overlap. |
| NFR1.4 | `booking_slot.booking_id` references `booking(id)` ON DELETE CASCADE and `booking_slot.room_id` and `booking.room_id` reference `room(id)` with no ON DELETE action, so a room that still has bookings cannot be deleted. On SQLite the clash read after a refusal runs after the rollback, outside any transaction. Store turns on SQLite foreign keys (`PRAGMA foreign_keys = ON`) on every connection it opens. A test deletes a booking and books the same half-hours again. |
| NFR1.5 | [Q1] = A. On SQLite the booking connection is opened with `isolation_level=None` (so Store issues its own `BEGIN IMMEDIATE`) and `timeout` set from one setting, `BOOKING_BUSY_SECONDS` in `db.py`, default 5; a test sets it to a fraction of a second. The step opens with `BEGIN IMMEDIATE`, inserts the booking and slot rows, then `COMMIT`. Store tells a busy wait from other errors by the `sqlite3.OperationalError` message "database is locked"; that one becomes a single busy error and the Api answers 503 `{"detail": "The system is busy. Please try again."}`. Only a unique-pair refusal (`sqlite3.IntegrityError` on the slot pair) becomes 409; any other database error is the fixed 500 sentence. The booking route is a plain `def` so FastAPI runs it in its worker pool; an `async def` route would block the whole server during the wait. SQLite runs in WAL mode (`PRAGMA journal_mode=WAL`, set when the tables are created) so list reads never take the write turn and never cause a false 503. A test holds a write open on a second connection with the short wait and expects 503. |
| NFR6.6 | The booking and slot tables and their indexes are created when the API starts, only if missing (`CREATE TABLE IF NOT EXISTS`), after the Room table. The SQL is plain: text and integer columns, `"end"` quoted, the key declared per engine inside `db.py`. Tested on SQLite; the PostgreSQL run is not met here (open item). |
| NFR4.11 | The Book a room section keeps one state at a time (loading, no-rooms, default, weekend, submitting, success, conflict, rejected); a refusal keeps the picked values. A frontend test covers each state. |

No retry, queue or backup is designed: one process, one database, no outside calls.

## Sources

- `reliability-requirements.md` of this Unit (nfr-requirements); `rules.md` BR3.8, BR3.12; `functional-spec.md`
- `tech-stack-decisions.md` of this Unit (nfr-requirements): plain SQL, 5 second wait, optional `psycopg` extra
- `contract-summary.md` (contract-design): `POST /api/v1/bookings`
- [Q1] in nfr-design-questions.md

## Assumptions & Open Questions

- [open] Removing a room that has bookings (US1.3, built in u4-my-bookings) is not settled: contract-summary.md speaks of keeping past bookings as history, while the foreign keys here refuse deleting a room with bookings. The u4 design must decide (delete its bookings and slots first, or mark the room removed) and change the keys here if needed.
- [open] The 503 answer is not yet listed in contract-summary.md; this Unit's Code Generation adds it.

- [open] NOT MET against Bolt 3's Definition of Done: the PostgreSQL overlap proof has no place where it runs (see the reliability requirements). The person must add it to Operation or accept the gap.
