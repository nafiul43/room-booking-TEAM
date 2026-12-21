# Unit Test Instructions: u2-rooms

## Frameworks and setup

- Backend: pytest with httpx (FastAPI's test client), linted with ruff; config in `backend/pyproject.toml`.
- Frontend: Vitest with Testing Library and jsdom; config in `frontend/vite.config.js`.
- Setup already exists from u1-skeleton (`make setup`).

## Commands for this Unit

Each runs as written from the project root.

| Purpose | Command |
|---|---|
| Backend tests of this Unit | `backend/.venv/bin/python -m pytest backend/tests/test_rooms_db.py backend/tests/test_rooms_api.py` |
| Frontend tests of this Unit | `npm --prefix frontend run test -- --run src/NameField.test.jsx src/api.test.js src/RoomList.test.jsx src/RoomForm.test.jsx src/RoomsSection.test.jsx` |
| Backend lint | `backend/.venv/bin/ruff check backend` |

The whole-project check is `make verify`; Build and Test runs it. The u1-skeleton tests must stay green.

## Test volume (Minimal strategy, workshop scope)

About 22 requirement-driven tests: 12 backend (Store 5, Api 7) and 10 frontend (name field and request helper 4, list 3, form 3). The workshop scope adds no extra floor.

## Coverage targets

No line-coverage floor applies in this scope and none is set. Behavioural targets: the database itself rejects "Orchid" then "orchid" (NFR6.4), and `make verify` runs every check with no manual step (NFR4.4). Neither is relaxed to make a test pass.

## Mocking and stubbing

- Frontend: `fetch` is replaced with a fake in each test; the browser's storage is the jsdom one, cleared between tests.
- Backend: no mocks. `DATABASE_URL` is set per test with `monkeypatch` to a SQLite file in pytest's temporary folder; the concurrency test uses two threads against the test client.

## Test data

Rooms are created inside each test; SQLite files live in the temporary folder and are removed afterwards.

## Sources

- `code-generation-plan.md` of this Unit
- the Testing Contract (TDD, Minimal strategy, workshop scope)
- `docs/technical-environment.md`: stack and commands

## Assumptions & Open Questions

None.
