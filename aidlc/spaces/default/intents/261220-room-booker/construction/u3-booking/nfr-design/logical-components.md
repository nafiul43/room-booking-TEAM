# Logical Components: u3-booking

| Component | Role in this Unit | Where the NFR patterns apply |
|---|---|---|
| WebApp | Book a room section (room, date, start, end, Book), shows the detail text of each refusal | NFR4.11 |
| Api | `POST /api/v1/bookings`, the checks of BR3.1 to BR3.7, 409 and 503 mapping, the 503 log line | NFR2.8, NFR2.10, NFR3.1, NFR2.11 |
| Store | Booking and slot tables created at start, the one-transaction save with the write turn taken first, the clash read, foreign keys on | NFR1.1 to NFR1.6, NFR2.9, NFR6.6 |
| Database (SQLite now, PostgreSQL in the deploy) | Enforces the unique room and half-hour pair and the cascade | NFR1.1, NFR1.4 |

## Failure domains

Same as u2-rooms: one process, one machine, one database. The page and Api reach the database only through Store, and only `roombooker/db.py` touches it.

## Sources

- components.md (domain-design): WebApp, Api, Store
- the other NFR design files of this Unit

## Assumptions & Open Questions

None.
