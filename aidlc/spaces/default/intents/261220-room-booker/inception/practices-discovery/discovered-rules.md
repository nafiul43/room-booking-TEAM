## Mandated

- ALWAYS write the test first for every behaviour.
- ALWAYS enforce the no-overlap booking rule in the database, on both SQLite and PostgreSQL, not only in a Python check before insert.
- ALWAYS return API errors as JSON `{"detail": "<message>"}`.
- ALWAYS start every API route with `/api`.
- ALWAYS show the `detail` message to the user in the frontend, with a 409 saying clearly that the room is already booked.
- ALWAYS use httpx as the HTTP client.
- ALWAYS write times as local office time, ISO 8601 strings without a time zone.
- ALWAYS read the user's name from the `X-User` request header.
- ALWAYS use plain SQL with a constraint for the booking rule, and keep database access in `roombooker/db.py`.
- ALWAYS keep all styles in `src/styles.css`.

## Forbidden

- NEVER change an existing assertion to make a test pass.
- NEVER use `requests`; use httpx.
- NEVER use an ORM for the booking rule.
- NEVER use a CSS framework or UI kit.
- NEVER use TypeScript.
- NEVER use Docker for local development; use it only for the deploy.
