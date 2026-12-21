# Functional Spec: u3-booking

Stories implemented here: US2.1 (book a room for a time slot) and US2.2 (be told clearly when a room is already booked), plus the booking half of US4.1's AC4.1.2 (asking for the name first). Remove a room (US1.3) and my bookings (US3.1, US3.2) are U4.

## Workflow: book a room

1. In the Book a room section the person picks a room, a date, a start and an end (BR3.11) and presses Book. With no name entered the page shows "Enter your name first" under the NameField, moves focus there and sends nothing (BR3.1, BR2.7). The button reads "Booking..." and is disabled while the request is open.
2. The page sends `POST /api/v1/bookings` with `{"room_id", "start", "end"}` and the `X-User` header; times are local text such as `2026-12-21T10:00`.
3. The API checks, in this order, and answers the first failure: the name (BR3.1), the room (BR3.2), the time format (BR3.3), same weekday and business hours (BR3.4), hour or half hour (BR3.5), end after start (BR3.6), start not in the past (BR3.7). Each refusal is `{"detail": "<message>"}` and nothing is saved.
4. Store saves the booking and its half-hour slot rows in one step (BR3.8). If the database refuses because a half-hour is already held, the whole step is undone, Store reads the earliest clashing booking's start and end, and the API answers 409 with "<room> is already booked from <start> to <end> on <day>." (BR3.9). Names are never in the message.
5. On 201 (BR3.10) the page says "Booked <room>, <day> <start> to <end>." in the status area. On 409 it shows the conflict alert; on any other refusal it shows the detail with role "alert". Refusals keep the picked values.

## State: BookingForm

| From | Event | To |
|---|---|---|
| (page load) | no rooms | no-rooms ("Add a room first.", form disabled) |
| (page load) | rooms exist | default |
| default | a Saturday or Sunday picked | weekend (hint, Book disabled) |
| weekend | a weekday picked | default |
| default | Book pressed with no name | default plus the NameField error, nothing sent |
| default | Book pressed with a name | submitting |
| submitting | 201 | success |
| submitting | 409 | conflict |
| submitting | other 4xx | rejected |
| success, conflict, rejected | any pick changed | default |

## Workflow: the database refuses an overlap

1. A booking covering 10:00 to 11:00 holds the slots 10:00 and 10:30. A booking covering 10:30 to 11:30 needs 10:30 and 11:00; 10:30 is already held, so the unique pair (room, 10:30) is refused by the database and the second booking is not saved.
2. A booking from 11:00 to 12:00 needs 11:00 and 11:30, which nobody holds, so it is saved (touching slots).
3. Two requests for overlapping times at the same moment race for the same unique pair; the database lets one in and refuses the other, so exactly one is saved.
4. The same SQL is used on SQLite and on PostgreSQL. A test inserts an overlapping slot straight into the database and expects it to be refused (AC2.2.4); on SQLite it runs here, and on PostgreSQL it runs where PostgreSQL exists (Q2 = A).

## Entity relationship view

See entities.md: Booking and BookingSlot.

```mermaid
graph LR
  Page[WebApp Book a room] -->|POST /api/v1/bookings, X-User| Api
  Api -->|checks BR3.1 to BR3.7| Api
  Api -->|booking and its half-hour slots, one step| Store
  Store -->|unique room and half-hour| DB[(SQLite or PostgreSQL)]
```

Text fallback: the page sends the booking; the API checks the rules; Store saves the booking with its half-hour slots in one step, and the database's unique pair refuses an overlap.

## Rules summary (derived from rules.md)

BR3.1 to BR3.7 refuse bad requests with 400 or 404; BR3.8 the database refuses an overlap; BR3.9 the 409 message with the taken time; BR3.10 the 201 answer; BR3.11 the booking form; BR3.12 slot rows go with their booking (foreign keys on, ON DELETE CASCADE). AC2.2.4 is met at the slot level (BR3.8); the PostgreSQL run is not met in this Unit (see below).

## Sources

- stories.md (user-stories): US2.1, US2.2, US4.1
- unit-of-work.md and unit-of-work-story-map.md (units-generation): U3
- contract-summary.md (contract-design): `POST /api/v1/bookings`
- components.md (domain-design): Booking owned by Store
- interaction-spec.md and mockups.md (refined-mockups): BookingForm and the Book a room section
- the functional design of u2-rooms: NameField, the name-first check, the room list
- [Q1], [Q2] and [Q3] answers in functional-design-questions.md

## Assumptions & Open Questions

- [assumption] BookingSlot is an extra entity that follows from Q1 = A (see entities.md).
- [open] NOT MET against Bolt 3's Definition of Done: the PostgreSQL overlap test is written here but has no place where it runs (no driver installed, CI names no PostgreSQL service); it must go into Operation or the gap be accepted (see rules.md).
- [open] Store's PostgreSQL support for running the API on PostgreSQL has no Unit yet (see rules.md).
