# Unit Test Instructions: u1-skeleton

## Frameworks and setup

- Backend: pytest with httpx (FastAPI's test client), linted with ruff. Config in `backend/pyproject.toml`.
- Frontend: Vitest with Testing Library and jsdom. Config in `frontend/vite.config.js`; matchers loaded from `frontend/src/setupTests.js`.
- One-time setup from the project root: `make setup` (creates `backend/.venv`, installs the backend with dev extras, runs `npm install` in `frontend/`).

## Commands for this Unit

Each runs as written from the project root.

| Purpose | Command |
|---|---|
| Backend tests of this Unit | `backend/.venv/bin/python -m pytest backend/tests/test_db.py backend/tests/test_health.py backend/tests/test_errors.py backend/tests/test_routes.py` |
| Frontend tests of this Unit | `npm --prefix frontend run test -- --run src/ApiBadge.test.jsx src/App.test.jsx src/ErrorMessage.test.jsx` |
| Backend lint | `backend/.venv/bin/ruff check backend` |

The whole-project check is `make verify`; Build and Test runs it.

## Test volume (Minimal strategy, workshop scope)

About 14 requirement-driven tests: 8 backend (Store connection 3, health 2, errors and prefix 3) and 6 frontend (badge 3 to 5 states, page shell 1, error display 1). The workshop scope adds no extra floor.

## Coverage targets

No line-coverage floor applies to this scope and none is set. The quality targets that do apply are behavioural: the 2 second badge limit (NFR4.3) and `make verify` running every check with no manual step (NFR4.4). Neither is relaxed to make a test pass.

## Mocking and stubbing

- Frontend: `fetch` is replaced with a fake in each badge test; fake timers prove the 2 second limit. No real network.
- Backend: no mocks. The health route is called through the test client; `DATABASE_URL` is set per test with pytest's `monkeypatch` and a temporary folder for SQLite files.
- The unexpected-error test registers a throwaway route that raises, on a test-only copy of the app, and checks the log with pytest's `caplog`.

## Test data

None stored. SQLite files are created in pytest's temporary folder and removed after each test.

## Sources

- `code-generation-plan.md` of this Unit
- the Testing Contract (TDD, Minimal strategy, workshop scope)
- `docs/technical-environment.md`: stack and commands

## Assumptions & Open Questions

None.
