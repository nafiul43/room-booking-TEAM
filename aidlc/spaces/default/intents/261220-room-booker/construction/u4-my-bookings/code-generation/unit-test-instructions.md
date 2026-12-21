# Unit Test Instructions: u4-my-bookings

## Frameworks and setup

- Backend: pytest with httpx (FastAPI's test client), linted with ruff; config in `backend/pyproject.toml`.
- Frontend: Vitest with Testing Library and jsdom; config in `frontend/vite.config.js`.
- Setup already exists from u1-skeleton (`make setup`).

## Commands for this Unit

Each runs as written from the project root.

| Purpose | Command |
|---|---|
| Backend tests of this Unit | `backend/.venv/bin/python -m pytest backend/tests/test_my_bookings_db.py backend/tests/test_my_bookings_api.py` |
| Frontend tests of this Unit | `npm --prefix frontend run test -- --run src/ConfirmDialog.test.jsx src/MyBookingsSection.test.jsx src/RoomList.test.jsx src/App.test.jsx` |
| Backend lint | `backend/.venv/bin/ruff check backend` |

The whole-project check is `make verify`; Build and Test runs it. The u1-skeleton, u2-rooms and u3-booking tests must stay green.

## Test volume (Minimal strategy, workshop scope)

About 35 requirement-driven tests: about 22 backend (Store about 12, Api about 10) and about 13 frontend (dialog 3, My bookings 6, Remove 3, page 1). The workshop scope adds no extra floor.

## Coverage targets

No line-coverage floor applies in this scope and none is set. Behavioural targets: cancel frees the half-hours at once (NFR1.9), a booking never lands on a removed room (NFR1.10), a removal that fails half-way changes nothing (NFR1.7), an older database is upgraded in place and the upgrade is safe to repeat (NFR6.7), and `make verify` runs every check with no manual step. None is relaxed to make a test pass.

## Mocking and stubbing

- Frontend: `fetch` is replaced with a fake in each test; browser storage is the jsdom one, cleared between tests; the clock is fixed where a date matters.
- Backend: no mocks. `DATABASE_URL` is set per test with `monkeypatch` to a SQLite file in pytest's temporary folder; the busy tests set `BOOKING_BUSY_SECONDS` to a fraction of a second and hold a write open on a second connection; the half-way failure test forces an error after the booking delete; the upgrade test builds an old-shape database by hand before starting the Store. Dates far in the past or future avoid a clock mock.

## Test data

Rooms and bookings are created inside each test; SQLite files live in the temporary folder and are removed afterwards.

## Sources

- `code-generation-plan.md` of this Unit
- the Testing Contract (TDD, Minimal strategy, workshop scope)
- `docs/technical-environment.md`: stack and commands

## Assumptions & Open Questions

- [open] PostgreSQL cannot run here (see the plan).
