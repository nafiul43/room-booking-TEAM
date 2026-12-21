# Functional Design Questions: u3-booking

Source: unit-of-work.md (U3), the stories US2.1 and US2.2 with their criteria, requirements.md (FR2.1 to FR2.6, NFR1, NFR3), contract-summary.md (`POST /api/v1/bookings`), bolt-plan.md (Bolt 3) and the interaction spec for BookingForm. Already settled: weekdays 08:00 to 18:00, times on the hour or half hour, no length limit within a day, end after start, start not in the past, room must exist, name from `X-User`, touching slots do not overlap, 409 for an overlap. Three points are open, and the first two decide how the biggest worry in the plan is proven.

## Q1. [Design] How should the database itself refuse an overlapping booking?

Why it matters: the team rule says the booking rule is plain SQL with a constraint, on SQLite and on PostgreSQL, and not only a check in Python. SQLite has no "no-overlap" constraint, and PostgreSQL has one of its own kind, so the two databases need a way that really holds on both, even for two requests at the same moment.

A. Half-hour slots. Because every booking starts and ends on the hour or half hour, a booking can be stored as the half-hour slots it covers, one row per slot (room, day, slot), with a plain UNIQUE constraint on the room and slot. Two overlapping bookings would need the same slot, so the database refuses the second one the same way on SQLite and on PostgreSQL, with the same SQL. The cost: one small extra table of slots next to the Booking table, and a booking and its slots must be saved together in one step.
B. A different mechanism per database. SQLite gets a trigger that refuses an insert when an overlapping booking exists (run inside a write lock); PostgreSQL gets its built-in exclusion constraint on the time range (it needs the `btree_gist` extension). Only one table, but two different pieces of SQL to keep right, and the PostgreSQL one cannot be tried here until PostgreSQL is available (Q2).
X. Other (please specify)

[Answer]: A

## Q2. [Trade] How do we prove the rule on PostgreSQL, when PostgreSQL is not installed on this laptop?

Why it matters: Bolt 3 promises the rule is proven on both databases. This machine has no PostgreSQL and no Python driver for it, and the rules forbid Docker for local work, so the PostgreSQL proof needs a decision. (Checked: there is no `postgres`, `psql` or `pg_ctl` on this machine, and neither `psycopg` nor `psycopg2` is installed.)

A. Prove it on SQLite now and write the PostgreSQL test now too, but run it only where a PostgreSQL exists: it is skipped here and run in the Operation phase on the mob laptop's Docker Compose and in CI. The Unit finishes with a clear note that the PostgreSQL run is still to come. Nothing new is installed here.
B. Install PostgreSQL on this laptop (for example with Homebrew) and add a PostgreSQL driver to the backend, so Bolt 3 proves both databases here. This is a change to your machine and a new dependency that the technical environment does not name, so I would need your go-ahead for each.
X. Other (please specify)

[Answer]: A

## Q3. [Trade] What should the "already booked" message say?

Why it matters: AC2.2.1 only says the page shows a message that the room is already booked. The page cannot read other people's bookings (decided in contract design), so naming who holds the room is out. What remains is whether the message also shows the taken time.

A. Say the room is already booked and show the time that is taken, for example "Orchid is already booked from 10:00 to 11:00 on Mon 21 Dec. Pick another time or room." Most useful to the person; the API has to send the clashing window (times only, never a name) and the page shows it.
B. Say only that the room is already booked at that time. Simplest and reveals nothing about others, but the person has to guess a free slot.
X. Other (please specify)

[Answer]: A
