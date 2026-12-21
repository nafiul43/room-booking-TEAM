# Rules: u3-booking

```yaml
rules:
  - id: BR3.1
    statement: A booking needs a name in the X-User header.
    category: validation
    applies_to: POST /api/v1/bookings
    trigger: a request to book with no usable X-User name
    logic: IF the X-User header is missing, blank, or cannot be decoded THEN refuse with 400 "Enter your name first." and save nothing. The page also stops before sending (BR2.7).
    violation: 400 {"detail": "Enter your name first."}
    source: AC4.1.2, contract XUser
  - id: BR3.2
    statement: The room must be given and must exist.
    category: validation
    applies_to: room_id, POST /api/v1/bookings
    trigger: a request to book
    logic: IF room_id is missing or not a whole number THEN refuse with 400 "Choose a room."; IF no room has that id THEN refuse with 404 "Room not found.". Nothing is saved.
    violation: 400 or 404 with detail
    source: AC2.1.5
  - id: BR3.3
    statement: Start and end are local times written as ISO 8601 text with no time zone.
    category: validation
    applies_to: start, end
    trigger: a request to book
    logic: The accepted forms are YYYY-MM-DDTHH:MM and YYYY-MM-DDTHH:MM:00; a space instead of T is not accepted. The body is read as plain JSON so these refusals are 400 and never the framework's 422. IF start or end is missing, is not a date and time like 2026-12-21T10:00, or carries a time zone (Z or +hh:mm) THEN refuse with 400 "Start and end must be local times like 2026-12-21T10:00.". Seconds, when given, must be zero. The saved value is written as YYYY-MM-DDTHH:MM.
    violation: 400 with that detail
    source: NFR3
  - id: BR3.4
    statement: A booking starts and ends on the same weekday, between 08:00 and 18:00.
    category: constraint
    applies_to: start, end
    trigger: a request to book with valid times
    logic: IF start and end are on different days THEN refuse with 400 "A booking must start and end on the same day."; IF the day is Saturday or Sunday, or start is before 08:00, or end is after 18:00 THEN refuse with 400 "Rooms can be booked Monday to Friday, 08:00 to 18:00.". A booking from 08:00 to 18:00 is allowed. Public holidays are ignored.
    violation: 400 with the detail above
    source: AC2.1.2, AC2.1.3, FR2.3
  - id: BR3.5
    statement: Start and end fall on the hour or the half hour.
    category: constraint
    applies_to: start, end
    trigger: a request to book with valid times
    logic: IF the minutes of start or end are not 00 or 30 THEN refuse with 400 "Times must be on the hour or half hour.".
    violation: 400 with that detail
    source: AC2.1.4, FR2.4
  - id: BR3.6
    statement: The end must be after the start; there is no limit on length beyond the business hours.
    category: validation
    applies_to: start, end
    trigger: a request to book with valid times
    logic: IF end is not after start THEN refuse with 400 "The end must be after the start.".
    violation: 400 with that detail
    source: AC2.1.5, FR2.5
  - id: BR3.7
    statement: A booking may not start in the past.
    category: validation
    applies_to: start
    trigger: a request to book with valid times
    logic: IF start is earlier than the current office time (the server's local time, to the minute) THEN refuse with 400 "The start is in the past.". Nothing is saved.
    violation: 400 with that detail
    source: AC2.1.5, FR2.6
  - id: BR3.8
    statement: Two bookings of one room never overlap. The database itself refuses an overlap; slots that only touch are accepted.
    category: constraint
    applies_to: Booking, BookingSlot, Store
    trigger: a booking that passed BR3.1 to BR3.7 is saved
    logic: Store saves the booking and one BookingSlot row for every half-hour from start up to (not including) end, in one step. The pair (room_id, slot_start) is unique in the database, so if any half-hour is already held the database refuses the insert and the whole step is undone (the booking and its slot rows are not saved). A booking ending at 11:00 holds 10:30 as its last half-hour, so one starting at 11:00 holds 11:00 and the two do not clash. This does not depend on a check made before the insert: two requests at the same moment save exactly one.
    details: Only a unique-pair violation becomes a 409; any other database error is an unexpected error (the fixed 500 sentence). Slot rows are inserted in ascending time order, so two requests never wait on each other in opposite orders. On PostgreSQL the failed step is rolled back before the clash is read; on SQLite a write waits for the lock for a few seconds rather than failing at once. Every statement quotes the column name "end".
    scope_of_the_guarantee: AC2.2.4 is met at the slot level. The database guarantees that no half-hour of a room is held twice, so a booking made through Store can never overlap another. A Booking row inserted with no slot rows would not be seen as an overlap by the database; the tests therefore insert overlapping slot rows straight into the database (not only through Store) and expect the database to refuse. The AC's wording "an overlapping booking inserted straight into the database" is narrowed to this by the person's choice Q1 = A.
    violation: the API answers 409 (BR3.9).
    source: AC2.2.1, AC2.2.2, AC2.2.3, AC2.2.4, NFR1, Q1
  - id: BR3.12
    statement: When a booking is deleted its half-hour slot rows go with it, so the half-hours are free again.
    category: constraint
    applies_to: BookingSlot, Store
    trigger: a booking row is deleted (cancelled in U4, or removed with its room in U4)
    logic: BookingSlot.booking_id references Booking with ON DELETE CASCADE, and Store switches foreign-key enforcement on for every SQLite connection it opens (SQLite leaves it off by default). BookingSlot.room_id references Room too, so a slot never points at a missing room. A test deletes a booking and then books the same half-hours again. U4 only has to delete the booking row; it never deletes slots by hand.
    violation: not applicable; if cascade were missing the freed time would still answer 409, which the test catches.
    source: AC3.2.1, AC2.2.2, Q1
  - id: BR3.9
    statement: A refused overlap is answered 409 and says which time is taken.
    category: policy
    applies_to: POST /api/v1/bookings
    trigger: the database refuses a booking because a half-hour is already held
    logic: IF the database refuses on a held half-hour THEN Store finds the existing booking that holds the earliest clashing half-hour and returns its start and end (times only, never its name or owner). If that booking was cancelled in the moment between the refusal and the read, the answer is still 409 with "<room> was just booked at that time. Please try again." The API answers 409 with a detail like "Orchid is already booked from 10:00 to 11:00 on Mon 21 Dec." The page shows that detail in a conflict alert and keeps the form values.
    violation: not applicable
    source: AC2.2.1, FR2.2, FR4.5, Q3
  - id: BR3.10
    statement: A saved booking is answered 201 with its id, room, name and times.
    category: policy
    applies_to: POST /api/v1/bookings
    trigger: a valid booking is saved
    logic: IF the booking is saved THEN answer 201 with id, room_id, room_name, user_name (the trimmed name), start and end in YYYY-MM-DDTHH:MM form.
    violation: not applicable
    source: AC2.1.1, contract Booking
  - id: BR3.11
    statement: The Book a room section offers only valid choices, keeps what the person picked after a refusal, and says what happened.
    category: policy
    applies_to: BookingForm
    trigger: the person uses the Book a room section
    logic: The start list offers 08:00 to 17:30 and the end list 08:30 to 18:00 in half-hour steps, the end list only after the chosen start; the date picker starts at today. A Saturday or Sunday shows a hint and disables Book. With no rooms the form is disabled and says "Add a room first." With no name the page shows "Enter your name first" under the NameField, moves focus there and sends nothing (BR2.7). While waiting the button reads "Booking..." and is disabled. A 409 shows the conflict alert (BR3.9), any other refusal shows its detail with role "alert", and both keep the picked values. A 201 says "Booked <room>, <day> <start> to <end>." in the status area. Times are sent as local text without a time zone.
    violation: not applicable
    source: AC2.1.1 to AC2.1.5, AC2.2.1, AC4.1.2, interaction-spec BookingForm
```

## Rules summary

| Rule | What it says | Applies to |
|---|---|---|
| BR3.1 | A name in X-User is needed, else 400 | Api, WebApp |
| BR3.2 | Room given and must exist, 400 or 404 | Api |
| BR3.3 | Local ISO times with no time zone | Api |
| BR3.4 | Same weekday, 08:00 to 18:00 | Api |
| BR3.5 | On the hour or half hour | Api |
| BR3.6 | End after start | Api |
| BR3.7 | Start not in the past | Api |
| BR3.8 | Database refuses overlap through unique half-hour slots; touching is fine | Store |
| BR3.9 | 409 with the taken time, never a name | Api, WebApp |
| BR3.10 | 201 with the booking | Api |
| BR3.11 | Booking form choices, states and messages | WebApp |

## Sources

- stories.md (user-stories): US2.1, US2.2, US4.1 with AC2.1.1 to AC2.2.4 and AC4.1.2
- requirements.md (requirements-analysis): FR2.1 to FR2.6, FR4.2, FR4.5, NFR1, NFR3
- contract-summary.md (contract-design): `POST /api/v1/bookings`, 201, 400, 404, 409, the Booking shape
- interaction-spec.md (refined-mockups): BookingForm
- rules.md of u2-rooms: BR2.7 (the name-first check) and the room list
- [Q1], [Q2] and [Q3] answers in functional-design-questions.md

## Assumptions & Open Questions

- [assumption] A start earlier than the server's current local time (to the minute) counts as the past (stories.md already states it).
- [assumption] There is no limit on how far ahead a booking can be made, since no story sets one.
- [open] NOT MET against Bolt 3's Definition of Done: that clause says the database rejects an overlap "on both SQLite and PostgreSQL, with a test that proves it". Per Q2 = A this Unit writes the PostgreSQL overlap test but it skips itself unless the `psycopg` driver is installed (declared as an optional extra, not installed here) and a `TEST_POSTGRES_URL` points at a PostgreSQL. CI as the team describes it runs only `make verify` and builds images and names no PostgreSQL service, so CI would skip it too. The PostgreSQL proof therefore has no place where it runs yet; it must be added to the Operation phase (Compose and CI with a PostgreSQL service) or the person must accept the gap.
- [open] Store's PostgreSQL support (connection, bound-parameter style, running the schema and rooms and bookings SQL at runtime) is not built by this Unit, so the API running on PostgreSQL in the deploy still has no Unit that builds it. The person must decide where it goes (Build and Test or Operation).
