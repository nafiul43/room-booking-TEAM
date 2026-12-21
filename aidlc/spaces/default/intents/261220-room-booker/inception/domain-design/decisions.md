# Architecture Decisions

## ADR-001: Three building blocks by layer

- **Context.** The app is small (rooms, bookings, one page). The team's rules already say `roombooker/db.py` is the only module that talks to the database and routes live in `roombooker/api.py`. [Q1]
- **Decision.** Split into WebApp, Api and Store. Rooms and bookings are entities owned by Store.
- **Consequences.** Positive: matches the stated layout, no cycles, Store can be tested against SQLite and PostgreSQL alone, Api against a test database. Negative: Api and Store grow as features are added; splitting them later is a rename, not a redesign.
- **Alternatives Rejected.** Rooms and Bookings blocks, each with its own routes and SQL: bookings depend on rooms, so the blocks would depend on each other, and database access would spread over two modules against the team rule. Rejected.

## ADR-002: Booking rules live in Api; the no-overlap rule lives in Store

- **Context.** The rules (weekdays 08:00 to 18:00, hour or half hour, end after start, not in the past) must be checked, and the no-overlap rule must hold even when two requests arrive together or an insert bypasses Api. [Q2] [NFR1]
- **Decision.** Api checks the rules before calling Store. Store enforces no-overlap with a database constraint, on SQLite and PostgreSQL, and Api turns that rejection into 409.
- **Consequences.** Positive: one place for the business rules; the database is the final guard for the one rule that must never fail. Negative: the rules are tested through the API rather than alone; the overlap rule is written for two databases.
- **Alternatives Rejected.** A separate Rules block: one more block for a handful of checks. A Python-only overlap check before insert: it fails under concurrent requests and is forbidden by the team rules.

## ADR-003: Rooms and bookings are owned by Store; the user's name is a value

- **Context.** There is no sign-in; the name arrives in the `X-User` header. No requirement asks for user records.
- **Decision.** Store owns Room and Booking. A Booking holds `user_name` as a plain value. Booking refers to Room by id.
- **Consequences.** Positive: simplest model, each entity has exactly one owner. Negative: names are not validated against any list, and renaming a person is not possible.
- **Alternatives Rejected.** A User entity: no requirement needs it, and it would add a table and a block with no behaviour.

## Sources

- requirements.md, stories.md, team-practices.md
- [Q1] and [Q2] answers in domain-design-questions.md

## Assumptions & Open Questions

None.
