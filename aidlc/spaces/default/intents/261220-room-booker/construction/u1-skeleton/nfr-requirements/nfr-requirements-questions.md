# NFR Requirements Questions: u1-skeleton

Source: requirements.md (NFR1 to NFR6), docs/technical-environment.md and the Functional Design of this Unit. The stack, `make verify`, the JSON error shape, the `/api` prefix and the `DATABASE_URL` rule are all settled by the documents, and the 2 second badge limit came from your answer in Functional Design. What the requirements do not give is any number for speed, load or availability. This is the one open point.

## Q1. [Trade] Should this Unit record any speed, load or availability targets?

Why it matters: a target becomes a test and a promise later, and the health route does no database work, so there is little to measure.

A. No. Record that none is set: one office, one process, one laptop, and no requirement asks for one. Nothing invented, nothing extra to test; if the deploy later needs an uptime figure it is set in Operation.
B. Yes, set simple ones now: for example the health route answers in under 200 ms, and the page loads in under 2 seconds on the office network. Gives something to test, but the numbers would be guesses with no requirement behind them.
X. Other (please specify)

[Answer]: A

## Consolidated Summary Confirmation

- No speed, load or availability targets are recorded for this Unit (Q1 = A). The only number is the 2 second badge limit from Functional Design.
- Requirements recorded: errors are `{"detail": ...}` with no internals in the message, every route starts with `/api`, the database comes from `DATABASE_URL` with SQLite by default and no secrets in code, `make verify` passes with tests first, and the health route is the system's one health check.
- The stack is the one the documents fix (Python 3.12 and FastAPI, React 18 with Vite in plain JavaScript, pytest, ruff, Vitest, one stylesheet); nothing new is chosen. Authentication is out of scope by design.

Does this all look correct before I generate the artifact?

[Answer]: Looks correct
