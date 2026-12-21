# NFR Design Questions: u3-booking

Source: the NFR requirements of this Unit (NFR1.2, NFR1.5) and the functional design (BR3.8). One point is open: how the booking step takes its turn on SQLite when two bookings arrive together.

## Q1. [Design] How should a booking take its turn in the database when another booking is being saved?

Why it matters: SQLite's normal way of starting a save can fail at once with "database is locked" instead of waiting the 5 seconds, which would show people a false "system is busy".

A. The booking step asks for the write turn at its very start (SQLite `BEGIN IMMEDIATE`) and waits up to 5 seconds for it. Bookings are then saved one at a time, the wait works as promised, and the unique half-hour pair is still the final guard. PostgreSQL ignores this and relies on the unique pair alone.
B. Use SQLite's normal start and rely only on the unique half-hour pair. Simpler, but a second booking may fail at once with "locked" and be answered 503 although the first would have finished in a moment.
X. Other (please specify)

[Answer]: A
