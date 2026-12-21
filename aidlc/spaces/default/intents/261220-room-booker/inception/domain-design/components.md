# Components

Three building blocks by layer [Q1], with booking rules in Api [Q2]. Rooms and bookings are entities owned by Store.

```yaml
components:
  - name: WebApp
    summary: The React page a staff member uses to manage rooms, book and cancel.
    behaviour: >
      One long page: header with name field and API badge, then Rooms, Book a room, My bookings.
      Keeps the entered name and sends it as the X-User header on every request. Shows the `detail`
      message of any error, with a 409 saying clearly that the room is already booked. Offers only
      half-hour times from 08:00 to 18:00. Asks for confirmation before removing a room or cancelling
      a booking. All styles are in src/styles.css.
    responsibilities:
      - Render rooms, the booking form and my bookings, with loading, empty, error and success states
      - Remember the user's name and send it as X-User
      - Show the API connection badge from GET /api/health
    depends_on:
      - component: Api
        interaction: reads and changes rooms and bookings over HTTP
        style: sync
    dependents: []
    external_dependencies: []
    entities: []
  - name: Api
    summary: The FastAPI routes that check input, apply the booking rules and answer in JSON.
    behaviour: >
      Every route starts with /api. Reads the user's name from the X-User header. Checks the booking
      rules before calling Store: start and end on the hour or half hour, within 08:00 to 18:00,
      Monday to Friday, end after start, start not in the past, room exists. Turns a Store overlap
      rejection into 409 and every error into {"detail": "<message>"}. Only the owner can cancel a
      booking; ended bookings cannot be cancelled. Removing a room cancels its future bookings and
      keeps past ones.
    responsibilities:
      - Routes for health, rooms, bookings and my bookings
      - Input checks and the booking rules
      - Error mapping to {"detail": "<message>"} with the right status
    depends_on:
      - component: Store
        interaction: reads and writes rooms and bookings
        style: sync
    dependents:
      - component: WebApp
        interaction: calls the routes
    external_dependencies: []
    entities: []
  - name: Store
    summary: The only module that talks to the database (roombooker/db.py).
    behaviour: >
      Plain SQL, no ORM. Creates the tables. Enforces that two bookings for the same room never
      overlap, in the database itself, on SQLite and on PostgreSQL; slots that only touch do not
      overlap. Removing a room and cancelling its future bookings happen together. The database is
      chosen by DATABASE_URL.
    responsibilities:
      - Own the Room and Booking entities and their tables
      - Enforce no-overlap with a database constraint
      - Keep all database access in one module
    depends_on: []
    dependents:
      - component: Api
        interaction: reads and writes rooms and bookings
    external_dependencies:
      - name: SQLite
        kind: database
        purpose: development database
      - name: PostgreSQL
        kind: database
        purpose: database in the Docker Compose deploy
    entities:
      - name: Room
        identifier: id
        attributes: [id, name, capacity]
      - name: Booking
        identifier: id
        attributes: [id, room_id, user_name, start, end]
        references:
          - entity: Room
            owned_by: Store
            relationship: each Booking is for one Room
```

## Component Diagram

```mermaid
graph LR
  WebApp -->|HTTP /api, X-User| Api
  Api -->|reads and writes| Store
  Store -->|SQL| DB[(SQLite or PostgreSQL)]
```

Text fallback: WebApp calls Api over HTTP; Api calls Store; Store uses the database.

## Component Summary

| Component | Purpose | Depends On | Dependents | Entities Owned |
|---|---|---|---|---|
| WebApp | The React page | Api | none | none |
| Api | Routes, checks, booking rules, JSON errors | Store | WebApp | none |
| Store | All SQL and the no-overlap constraint | none | Api | Room, Booking |

## Entity Ownership

| Entity | Owning Component | Identifier | Attributes | References |
|---|---|---|---|---|
| Room | Store | id | id, name, capacity | none |
| Booking | Store | id | id, room_id, user_name, start, end | Room (each Booking is for one Room) |

The user's name is a plain value on a Booking, not an entity, because there is no sign-in or user record.

## External Dependencies

| Component | Dependency | Kind | Purpose |
|---|---|---|---|
| Store | SQLite | database | development database |
| Store | PostgreSQL | database | Docker Compose deploy database |

## Rationale

| Component | Why it is a separate block |
|---|---|
| WebApp | Different language and runtime (JavaScript in the browser); changes with the design, not with the rules |
| Api | Owns the HTTP contract and the booking rules; changes when a rule or route changes |
| Store | The only code allowed to touch the database, as the team rules require; changes with the schema or database |

**Component-boundary options.**
- Option A, three blocks by layer: easy to follow, matches the module layout the team already stated, `db.py` stays the only database module. Cost: Api and Store grow with features. Reversible.
- Option B, Rooms and Bookings blocks: bookings depend on rooms so the blocks depend on each other, and database access would be split across modules, against the team rule.
- Recommendation and choice: Option A, chosen by the person [Q1]. Alternatives Rejected: Option B (see ADR-001).

**Rules placement.** Booking rules sit in Api, not in a Rules block [Q2]; see ADR-002.

## Sources

- requirements.md (requirements-analysis): FR1 to FR5, NFR1 to NFR6
- stories.md (user-stories): US1.1 to US5.2
- team-practices.md (practices-discovery): module layout, no ORM, no-overlap in the database, `X-User`, JSON errors
- [Q1] and [Q2] answers in domain-design-questions.md

## Assumptions & Open Questions

None.
