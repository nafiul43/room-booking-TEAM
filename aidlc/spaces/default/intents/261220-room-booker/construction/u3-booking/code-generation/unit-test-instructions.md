# Unit Test Instructions: u3-booking

## Frameworks and setup

- Backend: pytest with httpx (FastAPI's test client), linted with ruff; config in `backend/pyproject.toml`.
- Frontend: Vitest with Testing Library and jsdom; config in `frontend/vite.config.js`.
- Setup already exists from u1-skeleton (`make setup`).

## Commands for this Unit

Each runs as written from the project root.

| Purpose | Command |
|---|---|
| Backend tests of this Unit | `backend/.venv/bin/python -m pytest backend/tests/test_bookings_db.py backend/tests/test_bookings_api.py backend/tests/test_bookings_postgres.py` |
| Frontend tests of this Unit | `npm --prefix frontend run test -- --run src/bookingTimes.test.js src/BookingForm.test.jsx src/BookingSection.test.jsx` |
| Backend lint | `backend/.venv/bin/ruff check backend` |

The whole-project check is `make verify`; Build and Test runs it. The u1-skeleton and u2-rooms tests must stay green.

## Test volume (Minimal strategy, workshop scope)

About 30 requirement-driven tests: about 20 backend (Store 8, Api about 12) and about 10 frontend (times helper 2, form 6, section 2), plus one PostgreSQL overlap test that skips itself unless a PostgreSQL and the `psycopg` extra exist. The workshop scope adds no extra floor.

## Coverage targets

No line-coverage floor applies in this scope and none is set. Behavioural targets: the database itself refuses two slot rows for one room and half-hour (NFR1.1), one of two parallel overlapping requests is saved (NFR1.2), and `make verify` runs every check with no manual step (NFR4.4). Neither is relaxed to make a test pass.

## Mocking and stubbing

- Frontend: `fetch` is replaced with a fake in each test; browser storage is the jsdom one, cleared between tests; the clock is fixed where a date matters.
- Backend: no mocks. `DATABASE_URL` is set per test with `monkeypatch` to a SQLite file in pytest's temporary folder; the concurrency test uses two threads; the busy test sets `BOOKING_BUSY_SECONDS` to a fraction of a second and holds a write open on a second connection; the "past" tests use dates far in the past or future so no clock mock is needed.

## Test data

Rooms and bookings are created inside each test; SQLite files live in the temporary folder and are removed afterwards.

## Sources

- `code-generation-plan.md` of this Unit
- the Testing Contract (TDD, Minimal strategy, workshop scope)
- `docs/technical-environment.md`: stack and commands

## Assumptions & Open Questions

- [open] The PostgreSQL test cannot run here (see the plan).
