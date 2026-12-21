# Domain Design Questions

Source: requirements.md, stories.md and the team's rules. Those rules already fix part of the shape: `roombooker/db.py` is the only module that talks to the database, routes live in `roombooker/api.py`, the no-overlap rule is plain SQL with a constraint (no ORM), and the page is plain-JavaScript React. This stage only decides the building blocks and who owns what.

## Q1. [Trade] How should the code be split into building blocks?

Why it matters: it sets the boundaries every later stage builds on, and what a test can replace with a stub.

A. Three blocks by layer: WebApp (React page), Api (routes, input checks, the `X-User` name, JSON errors) and Store (all SQL, including the no-overlap constraint). Rooms and bookings are entities inside them. Easy to follow and matches the stated module layout. Cost: Api and Store grow as features are added. Easy to change later.
B. Two feature blocks, Rooms and Bookings, each with its own routes and SQL, plus WebApp. Cost: bookings need rooms, so the two blocks depend on each other, and it breaks the rule that `db.py` is the only module touching the database.
X. Other (please specify)

[Answer]: A

## Q2. [Trade] Where do the booking rules live (08:00 to 18:00 on weekdays, hour or half hour, end after start, not in the past)?

Why it matters: the same rules are checked by the page lists and by the server, and the no-overlap rule must be enforced by the database.

A. In Api, before it calls Store. Store holds only the no-overlap constraint and plain reads and writes. Simple; the rules are tested through the API.
B. In a separate Rules block that Api calls. Easier to test alone, but one more block for a handful of checks.
X. Other (please specify)

[Answer]: A

## Consolidated Summary Confirmation

- Three building blocks by layer: WebApp (React page), Api (routes, booking rules, `X-User` name, JSON errors) and Store (all SQL in `db.py`, including the no-overlap constraint). Rooms and Bookings are entities, not blocks (Q1 = A).
- Booking rules (weekdays 08:00 to 18:00, hour or half hour, end after start, not in the past) are checked in Api before it calls Store; Store enforces only the no-overlap constraint (Q2 = A).
- Entity ownership: Room and Booking are both owned by Store. Booking references Room by room id. The user's name is a plain value on a Booking, not an entity.
- Dependencies: WebApp calls Api; Api calls Store; Store uses SQLite or PostgreSQL as an external dependency. No cycles.

Does this all look correct before I generate the artifact?

[Answer]: Looks correct
