# Room Booker: Requirements

## Intent analysis

Staff in one office book a meeting room for a time slot and see when rooms are free, on a simple web page. The one promise that matters: a room is never double-booked, even when two people book at the same moment. [desc] [docs/vision.md]

Users are office staff who book rooms for meetings of 2 to 20 people. There is no sign-in: the page asks for the person's name and sends it in an `X-User` header. [docs/vision.md]

Inputs read for this stage: docs/vision.md (the initial request), docs/technical-environment.md, and the confirmed team practices in `team-practices.md` (practices-discovery) [memory: team-practices]. No intent statement or scope document exists for this workshop workflow, so the vision document stands in for both.

Priorities use MoSCoW: Must, Could.

## Functional requirements

### FR1. Rooms

- **FR1.1 (Must)** The system shall let a user create a room with a name and a capacity. [docs/vision.md, In scope]
  - Given no room named "Orchid" exists, When a user creates room "Orchid" with capacity 8, Then the room is saved and appears in the room list.
  - Given a request with a blank name or a capacity that is not a whole number of at least 1, When it is submitted, Then it is rejected with a `{"detail": "<message>"}` error and no room is saved.
- **FR1.2 (Must)** The system shall list all rooms with their name and capacity. [docs/vision.md, In scope]
  - Given two rooms exist, When a user opens the rooms page, Then both are shown with name and capacity.
- **FR1.3 (Must)** The system shall let a user remove a room, and removing a room cancels all of its bookings that have not yet ended. [Q4] [docs/vision.md, Open questions]
  - Given room "Orchid" has one booking tomorrow and one last week, When it is removed, Then the room no longer appears in the list, tomorrow's booking is cancelled, and last week's booking is kept as history.
  - Given a room that does not exist, When a user removes it, Then the system answers with a `{"detail": "<message>"}` error that says the room was not found.

### FR2. Booking a room

- **FR2.1 (Must)** The system shall let a user book a room for a time slot given by a start time and an end time, recorded against the name in the `X-User` header. [docs/vision.md, In scope] [docs/technical-environment.md, Rules]
  - Given room "Orchid" is free on Monday 10:00 to 11:00 and the header `X-User: Sam`, When Sam books it, Then the booking is saved for Sam and shown in Sam's bookings.
- **FR2.2 (Must)** The system shall refuse a booking whose time slot overlaps an existing booking of the same room, answering HTTP 409 with a message that says the room is already booked. Two slots that only touch (one ends at 11:00, the next starts at 11:00) do not overlap. [docs/vision.md, In scope] [docs/technical-environment.md, Rules]
  - Given Sam holds "Orchid" 10:00 to 11:00, When Alex books "Orchid" 10:30 to 11:30, Then the answer is 409 and the message says the room is already booked.
  - Given Sam holds "Orchid" 10:00 to 11:00, When Alex books "Orchid" 11:00 to 12:00, Then the booking is saved.
- **FR2.3 (Must)** The system shall accept a booking only when it starts and ends on the same day, on a weekday (Monday to Friday), between 08:00 and 18:00 office time. [Q1] [Q3]
  - Given a booking from Saturday 10:00 to 11:00, When it is submitted, Then it is rejected with a `{"detail": "<message>"}` error naming the business hours.
  - Given a booking from Monday 17:00 to 19:00, When it is submitted, Then it is rejected for ending after 18:00.
  - Given a booking from Monday 08:00 to 18:00, When it is submitted and the room is free, Then it is saved.
- **FR2.4 (Must)** The system shall accept a start time and an end time only on the hour or the half hour. [Q2]
  - Given a booking from 10:15 to 11:00, When it is submitted, Then it is rejected with a `{"detail": "<message>"}` error saying times must be on the hour or half hour.
- **FR2.5 (Must)** The system shall impose no limit on the length of a booking beyond FR2.3, and shall refuse a booking whose end is not after its start. [Q3] [assumption]
  - Given a booking from 11:00 to 10:00, When it is submitted, Then it is rejected with a `{"detail": "<message>"}` error.
- **FR2.6 (Must)** The system shall refuse a booking for a room that does not exist, and a booking that starts in the past, with a `{"detail": "<message>"}` error. [assumption]
  - Given a booking that starts yesterday, When it is submitted, Then it is rejected.

### FR3. Your own bookings

- **FR3.1 (Must)** The system shall list the bookings made under the name in the `X-User` header, with room, start and end. [docs/vision.md, In scope]
  - Given Sam has two bookings and Alex has one, When Sam opens "my bookings", Then only Sam's two are shown.
- **FR3.2 (Must)** The system shall let a user cancel one of their own bookings, after which the slot is free to book again. [docs/vision.md, In scope]
  - Given Sam holds "Orchid" 10:00 to 11:00, When Sam cancels it, Then it disappears from Sam's bookings and Alex can book that slot.
- **FR3.3 (Must)** The system shall refuse to cancel a booking made under a different name than the `X-User` header, and a booking that does not exist, with a `{"detail": "<message>"}` error. [assumption]
  - Given Sam holds a booking, When Alex tries to cancel it, Then the booking is kept and the answer is an error.

### FR4. Web pages

- **FR4.1 (Must)** The system shall provide a web page to create, list and remove rooms. [docs/vision.md, In scope] [Q4]
- **FR4.2 (Must)** The system shall provide a web page to book a room for a time slot. [docs/vision.md, In scope]
- **FR4.3 (Must)** The system shall provide a web page that shows the user's own bookings and lets them cancel one. [docs/vision.md, In scope]
- **FR4.4 (Must)** Every page shall ask for the user's name once and send it in the `X-User` header on every request; there is no sign-in. [docs/vision.md, Out of scope] [docs/technical-environment.md, Rules]
- **FR4.5 (Must)** Every page shall show the `detail` message of an error to the user, and a 409 shall say clearly that the room is already booked. [docs/technical-environment.md, Rules]
  - Given two people try to book the same slot, When the second request is answered 409, Then the page shows a message that says the room is already booked.
- **FR4.6 (Must)** The system shall provide `GET /api/health` answering `{"status": "ok"}`, and the page shall show an "API connected" badge when that route answers. [docs/technical-environment.md, Rules]
  - Given the API is running, When the page loads, Then the badge reads "API connected"; Given the API is stopped, Then it reads "API not reachable".

### FR5. Stretch goals (only if time allows)

- **FR5.1 (Could)** The system shall show when a room is free on a given day. [docs/vision.md, Stretch goals]
- **FR5.2 (Could)** The system shall find a room whose capacity fits a group size and that is free at a given time. [docs/vision.md, Stretch goals]

## Non-functional requirements

- **NFR1 (Must)** No two bookings of one room overlap, even when two booking requests arrive at the same moment, on SQLite in development and on PostgreSQL in the deploy. The database itself shall enforce this, not only a check in Python before the insert. Pass criterion: when two overlapping booking requests are sent at once, exactly one is saved and the other is answered 409; and inserting an overlapping booking directly into the database fails. [docs/vision.md] [docs/technical-environment.md, Rules] [memory: team-practices]
- **NFR2 (Must)** Every endpoint shall return errors as JSON `{"detail": "<message>"}`, and every route shall start with `/api`. [docs/technical-environment.md, Rules]
- **NFR3 (Must)** Times shall be local office time, written as ISO 8601 strings without a time zone. [docs/technical-environment.md, Rules]
- **NFR4 (Must)** Every behaviour shall have a test written before the code, and `make verify` (ruff, backend tests, frontend tests, frontend build) shall pass. Pass criterion: `make verify` exits 0. [docs/technical-environment.md, Rules and Commands] [memory: team-practices]
- **NFR5 (Must)** The product shall be deployable with Docker Compose on the team's mob laptop (PostgreSQL, the API, and nginx serving the frontend on port 8080), with GitHub Actions running `make verify` and building both images on every push. This is built in the Operation phase. [docs/technical-environment.md, Deployment]
- **NFR6 (Must)** Booking data shall be kept in the database selected by the `DATABASE_URL` environment variable, SQLite when it is not set. [docs/technical-environment.md, Stack]

## Constraints

- Backend: Python 3.12 or later, FastAPI, standard-library `sqlite3`; frontend: React 18 with Vite in plain JavaScript on Node.js 24; tests with pytest and Vitest with Testing Library; lint with ruff. [docs/technical-environment.md, Stack]
- The booking rule shall be plain SQL with a constraint, with database access only in `roombooker/db.py`. [docs/technical-environment.md, Rules] [docs/technical-environment.md, Prohibited]
- Not allowed: `requests` (use `httpx`), an ORM for the booking rule, a CSS framework or UI kit, TypeScript, and Docker for local development. [docs/technical-environment.md, Prohibited]
- All styles live in `src/styles.css`. [docs/technical-environment.md, Project layout]

## Assumptions

- A room name is unique, and a capacity is a whole number of at least 1. Reason: the vision gives no uniqueness or bound, and a duplicate name would make the room list ambiguous. [assumption]
- A booking that has already ended is kept as history and cannot be cancelled. Reason: cancelling the past changes no room's availability. [assumption]
- Business-hours checks use the server's office time and ignore public holidays. Reason: the vision names none. [assumption]
- Anyone may create or remove a room, since there is no sign-in and no roles. [assumption]
- A booking of exactly the length of one day's business hours (08:00 to 18:00) is allowed, by Q3's answer of no limit. [Q3]

## Out of scope

- Sign-in: the page asks for a name and sends it in `X-User`. [docs/vision.md, Out of scope]
- Recurring bookings. [docs/vision.md, Out of scope]
- Calendar sync. [docs/vision.md, Out of scope]
- Mobile apps. [docs/vision.md, Out of scope]
- Editing a booking (cancel and book again instead). [assumption]

## Open questions

- None blocking. The four open questions in docs/vision.md are answered: business hours (Q1), booking step (Q2), longest booking (Q3), room removal (Q4). The assumptions above are confirmed or changed at the stages that use them.

## Sources

- [desc] Initial description: "Read docs/vision.md and build what it describes"
- [scope] Workflow-selected scope: workshop
- docs/vision.md: the product description, scope and open questions
- docs/technical-environment.md: stack, rules, prohibited tools and deployment
- team-practices.md (practices-discovery): confirmed practices
- [Q1] [Q2] [Q3] [Q4]: the person's answers in `requirements-analysis-questions.md`

## Assumptions & Open Questions

- Assumptions are listed under Assumptions above; none has been confirmed by the person yet.
