# Build Instructions

## Prerequisites

- Python 3.12 or later (3.14.2 is installed here) and Node with npm (Node 22 is installed here; the documents name 24).
- No Docker, no PostgreSQL and no cloud account are needed for local work (team rule).

## Install

Run from the project root:

| Step | Command |
|---|---|
| Create the backend environment and install the app with its test tools | `make setup` (runs `python3 -m venv backend/.venv`, installs `backend[dev]`, then `npm --prefix frontend install`) |

## Environment

- `DATABASE_URL` picks the database. With none set the API uses the SQLite file `roombooker.db` (NFR6.3). No connection string, password or key is written in code (NFR6.1).
- `BOOKING_BUSY_SECONDS` (default 5) is how long a write waits before answering 503; tests shorten it.
- Local run: `make backend` (API on port 8000) and `make frontend` (Vite dev server, which proxies `/api`).

## Build and check

| Purpose | Command |
|---|---|
| Everything, in one step | `make verify` (ruff, backend tests, frontend tests, frontend build) |
| Backend lint | `backend/.venv/bin/ruff check backend` |
| Backend tests | `backend/.venv/bin/python -m pytest backend/tests` |
| Frontend tests | `npm --prefix frontend run test -- --run` |
| Frontend build | `npm --prefix frontend run build` (writes `frontend/dist/`) |

`make verify` is the single check and needs no manual step (NFR4.4).

## Build verification

A good build prints `All checks passed!` from ruff, a pytest line ending in `passed`, a Vitest line `Tests ... passed`, and `built in ...` from Vite with the files `dist/index.html`, one CSS and one JS file.

## Troubleshooting

- `make setup` fails on the venv step: check `python3 --version` is 3.12 or later.
- A PostgreSQL test shows as skipped: expected here. It runs only when the `postgres` extra (psycopg) is installed and `TEST_POSTGRES_URL` points at a PostgreSQL.
- A Starlette warning about `httpx2` appears: harmless, left alone.
- `npm audit` reports 6 findings in development tools: not acted on; none ships in the built page.
- Port 8000 or 5173 in use: stop the other program, then start again.

## Sources

- `code-generation-plan.md`, `unit-test-instructions.md` and `code-summary.md` of u1-skeleton, u2-rooms, u3-booking and u4-my-bookings (code-generation)
- `Makefile` and `docs/technical-environment.md`

## Assumptions & Open Questions

- [assumption] The documents' Node 24 and Python 3.12 are minimums met or exceeded here (Node 22 is below the documented 24; the build and tests pass on it).
- [open] No PostgreSQL build or run exists yet (see `build-and-test-summary.md`).
