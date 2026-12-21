# Units of Work

Four vertical slices [Q1], each cutting through WebApp, Api and Store. All four are built as one deployable app (one FastAPI service plus one React page); deployment itself is Operation work.

| Unit ID | Directory | Kind | Size | Deployment model |
|---|---|---|---|---|
| U1 | u1-skeleton | service | S | shared: the one app |
| U2 | u2-rooms | service | S | shared: the one app |
| U3 | u3-booking | service | M | shared: the one app |
| U4 | u4-my-bookings | service | M | shared: the one app |

## U1 u1-skeleton (walking skeleton)

- **Description.** The smallest working integrated slice: the project set up and the page talking to the API.
- **Boundaries.** WebApp: the page shell (header, skip link, API badge, empty section headings) and the Vite dev proxy for `/api`. Api: `GET /api/health` returning `{"status": "ok"}` and the JSON error shape. Store: the database module with a connection chosen by `DATABASE_URL` and table creation, with no tables yet.
- **Responsibilities.** The Makefile (`setup`, `backend`, `frontend`, `test`, `verify`), ruff, pytest and Vitest wiring, and `make verify` passing. The badge reads "API connected" or "API not reachable".
- **Builds screens and controls.** Header and API badge (mockups.md Header; ApiBadge in interaction-spec.md), the page shell with the three section headings, the skip link.
- **Constraints.** Test first; no CSS framework; styles in `src/styles.css`; every route starts with `/api`.
- **Likely folders.** `backend/roombooker/`, `frontend/src/`, `Makefile`.

## U2 u2-rooms

- **Description.** Create, list and name the person.
- **Boundaries.** Store: the Room table and the unique room name constraint. Api: create room and list rooms routes with their checks. WebApp: the Rooms section (RoomList without Remove, RoomForm) and the name field.
- **Responsibilities.** Rooms can be created and listed; a duplicate or invalid room is refused with a `detail` message; the entered name is kept and sent as `X-User`.
- **Builds screens and controls.** Rooms section: list, empty state, add form (mockups.md Section 1); NameField (Header).
- **Constraints.** Room names are unique, enforced in Store as well as checked in Api.
- **Likely folders.** `backend/roombooker/api.py`, `db.py`, `frontend/src/`.

## U3 u3-booking

- **Description.** Book a room without ever double-booking.
- **Boundaries.** Store: the Booking table and the database no-overlap rule on SQLite and PostgreSQL. Api: create booking with all the booking rules (weekdays 08:00 to 18:00, hour or half hour, end after start, not in the past, room exists) and the 409 mapping. WebApp: the Book a room section (BookingForm with date picker and half-hour lists).
- **Responsibilities.** A booking is saved or refused with a clear message; two simultaneous overlapping bookings save exactly one; slots that only touch are accepted.
- **Builds screens and controls.** Book a room section and its conflict, rejected, success and no-rooms states (mockups.md Section 2).
- **Constraints.** The no-overlap rule is plain SQL with a constraint, with a test that proves the database rejects an overlapping insert, not only a Python pre-check.
- **Likely folders.** `backend/roombooker/`, `frontend/src/`.

## U4 u4-my-bookings

- **Description.** See and cancel your own bookings, and remove a room.
- **Boundaries.** Store: list bookings by name, cancel a booking, and remove a room while cancelling its future bookings in one step. Api: my-bookings route, cancel route (owner only, not ended), remove-room route. WebApp: the My bookings section and the remove-room and cancel confirmation dialogs.
- **Responsibilities.** Only your own bookings are listed; cancelling frees the slot; removing a room keeps past bookings and cancels future ones.
- **Builds screens and controls.** My bookings section (mockups.md Section 3), the Remove button on the Rooms list, ConfirmDialog (interaction-spec.md).
- **Constraints.** Ended bookings cannot be cancelled; Remove asks for confirmation.
- **Likely folders.** `backend/roombooker/`, `frontend/src/`.

## Not built in a Unit

Mockups.md Section 4 (free times for a day, find a room for a group) is drawn but belongs to US5.1 and US5.2, which no Unit builds [Q2]. Docker Compose and CI are Operation work.

## Sources

- components.md and decisions.md (domain-design): WebApp, Api, Store; ADR-001 to ADR-003
- stories.md (user-stories) and requirements.md (requirements-analysis)
- mockups.md and interaction-spec.md (refined-mockups)
- [Q1] and [Q2] answers in units-generation-questions.md

## Assumptions & Open Questions

None.
