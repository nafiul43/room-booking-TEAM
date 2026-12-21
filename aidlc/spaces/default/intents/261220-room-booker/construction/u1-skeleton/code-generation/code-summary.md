# Code Summary: u1-skeleton

## Files created

- `Makefile`: `setup`, `backend`, `frontend`, `test`, `verify`; uses `python3.12` when installed, otherwise `python3`.
- Backend: `backend/pyproject.toml`, `backend/roombooker/__init__.py`, `backend/roombooker/api.py` (`create_app()` factory, `GET /api/health`, three error handlers), `backend/roombooker/db.py` (`database_url()`, `connect()`), and tests `test_db.py`, `test_health.py`, `test_errors.py`, `test_routes.py`.
- Frontend: `frontend/package.json`, `vite.config.js`, `index.html`, `src/main.jsx`, `App.jsx`, `ApiBadge.jsx`, `ErrorMessage.jsx`, `styles.css`, `setupTests.js`, and tests `ApiBadge.test.jsx`, `App.test.jsx`, `ErrorMessage.test.jsx`.
- Created by setup, not source: `backend/.venv`, `frontend/node_modules`, `frontend/dist`, `frontend/package-lock.json`.

## Key decisions

- `api.py` has a `create_app()` factory plus a module-level `app`, so a test can add a throwaway route that raises, on its own copy of the app.
- An unexpected error answers 500 with the fixed sentence and the real error goes to the log only (nfr-design Q1 = A).
- The badge makes one request on load with a 2 second abort and no retry.
- `db.py` opens SQLite only; a PostgreSQL URL is refused with an error naming the scheme. PostgreSQL support comes with U3.
- No table, entity, field or column was added.

## Test coverage

16 tests, all written first (TDD): 9 backend (Store 3, health 2, errors 3, route prefix 1) and 7 frontend (badge 5, page shell 1, error display 1). No coverage floor applies in the workshop scope. `make verify` passed: ruff clean, 9 backend and 7 frontend tests green, frontend build built.

## Written but not run

None skipped. The live page was not opened in a browser: the developer checked `GET /api/health` through the Vite proxy (200 `{"status": "ok"}`) and the badge text is covered by tests with `fetch` faked.

## Deviations from the plan

- 16 tests instead of "about 14" (two extra badge and validation cases).
- `test_routes.py` passed on its first run, since the health route already met the prefix rule; its Red step was `test_errors.py`.
- Added `@testing-library/dom`, a peer dependency of `@testing-library/react` 16.
- Built on Python 3.14 and Node 22 (the documents ask for Python 3.12 or later and Node 24).

## Open notes

- pytest warns that `httpx` with Starlette's test client is deprecated in favour of `httpx2`. Team rules require httpx, so it was left alone.
- `npm install` reported 6 dev-tooling vulnerabilities; no `npm audit fix` was run.

## Sources

- `code-generation-plan.md` and `unit-test-instructions.md` of this Unit
- `functional-spec.md`, `rules.md`, `entities.md`, `performance-design.md`, `security-design.md`, `contract-summary.md`, `unit-of-work.md` and `requirements.md` (the inputs this Unit consumed)

## Assumptions & Open Questions

None.
