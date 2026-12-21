# Code Generation Plan: u1-skeleton

## Summary

- Builds: the walking skeleton: a health route in the API, a page with an "API connected" badge, the shared error display, and the `make verify` check
- Touches: `Makefile`, `backend/` (pyproject, `roombooker/api.py`, `roombooker/db.py`, `tests/`) and `frontend/` (package.json, vite config, `src/` components, `src/styles.css`, tests)
- Tests: about 14 small tests written first (TDD): 8 backend with pytest and httpx, 6 frontend with Vitest and Testing Library

This Unit adds no table, entity, field or column (entities.md: none). The Store only learns how to open a connection chosen by `DATABASE_URL`.

## Method

Test-driven, as the team affirmed: for each behaviour a failing test is written first and its failing output recorded, then the least code that passes, then a clean-up while green. No existing assertion is ever changed to make a test pass. Every command below runs from the project root.

## Steps

### Step 1: Project structure and production configuration skeleton
- [x] Create `backend/pyproject.toml`: package `roombooker`, Python 3.12 or later, runtime dependencies `fastapi` and `uvicorn`, dev extras `pytest`, `ruff` and `httpx` (NFR6.1, tech-stack-decisions). Ruff and pytest settings live here.
- [x] Create `backend/roombooker/__init__.py` (empty package marker).
- [x] Create `frontend/package.json` (scripts `dev`, `build`, `test`; React 18, Vite, Vitest, Testing Library, jsdom), `frontend/vite.config.js` (forwards `/api` to `http://localhost:8000`; Vitest uses jsdom) and `frontend/index.html`.
- [x] Create `Makefile` with `setup`, `backend`, `frontend`, `test` and `verify` (NFR4.4). It uses `python3.12` when installed, otherwise `python3`.

### Step 2: Bootstrap the test runner and record the unit-scoped commands
- [x] Run `make setup` so pytest, ruff, httpx, Vitest and Testing Library can run.
- [x] Add `frontend/src/setupTests.js` (loads the Testing Library matchers) and confirm both runners start with no tests yet.
- [x] Record the exact commands in `unit-test-instructions.md` (already written before approval).

### Step 3: Store, connection chosen by `DATABASE_URL` (data access). Red, Green, Refactor
Implements NFR6.1 and NFR6.3.
- [x] Red: `backend/tests/test_db.py` fails: with no `DATABASE_URL` the Store opens a SQLite file and answers a trivial query; with `DATABASE_URL=sqlite:///<path>` it opens that file; with a scheme it does not yet support it raises a clear error naming the scheme. Record the failing output.
- [x] Green: `backend/roombooker/db.py` with `database_url()` and `connect()`; SQLite through the standard `sqlite3` module only. PostgreSQL support arrives with U3 (the no-overlap rule), where it is first needed; until then `connect()` refuses it with a clear message, which the third test covers.
- [x] Refactor while green.

### Step 4: Business logic: the health answer (BR1.1). Red, Green, Refactor
- [x] Red: `backend/tests/test_health.py` fails: `GET /api/health` answers 200 `{"status": "ok"}`, with and without an `X-User` header, and uses no database (the test points `DATABASE_URL` at an unusable location and still gets 200). Record the failing output.
- [x] Green: in `backend/roombooker/api.py`, the FastAPI app and `GET /api/health` returning `{"status": "ok"}` (NFR2.3: reads no header).
- [x] Refactor while green.

### Step 5: API / endpoint: error shape and prefix (BR1.5). Red, Green, Refactor
Implements NFR2.1, NFR2.2, NFR2.4 and NFR4.7.
- [x] Red: `backend/tests/test_errors.py` and `backend/tests/test_routes.py` fail:
  - an unknown path answers 404 with JSON `{"detail": "<message>"}`;
  - a request the framework rejects (a wrong method on the health route) answers with one readable sentence in `detail`, never a list;
  - a route that raises an unexpected error answers 500 with exactly `{"detail": "Something went wrong on the server. Please try again."}`, and the real error text appears in the server log but not in the answer (Q1 = A);
  - every route the app registers, apart from the framework's own documentation routes, starts with `/api`.
  Record the failing output.
- [x] Green: the three error handlers in `api.py` (unexpected error, framework-rejected request, a route's own refusal) and a logger call that writes the stack trace for the unexpected case.
- [x] Refactor while green.

### Step 6: Frontend behavior: API badge (BR1.2, BR1.3, BR1.4). Red, Green, Refactor
Implements AC4.2.1, AC4.2.2, NFR4.3, NFR4.5 and NFR4.6.
- [x] Red: `frontend/src/ApiBadge.test.jsx` fails, with `fetch` faked:
  - first it reads "Checking API...";
  - after a 200 answer `{"status": "ok"}` it reads "API connected";
  - when the request fails, answers a non-200 status, or answers something other than `{"status": "ok"}`, it reads "API not reachable";
  - when no answer comes within 2 seconds (fake timers) it reads "API not reachable" and the request is aborted;
  - one health request is made per load, with no retry.
  Record the failing output.
- [x] Green: `frontend/src/ApiBadge.jsx` (one check on mount, a 2 second abort, no retry; `data-testid="api-badge"`).
- [x] Refactor while green.

### Step 7: Frontend behavior: page shell and shared error display (BR1.5)
- [x] Red: `frontend/src/App.test.jsx` and `frontend/src/ErrorMessage.test.jsx` fail: the page shows a "Skip to content" link as the first focusable element, one `h1`, `h2` headings Rooms, Book a room and My bookings, and the badge; the error display shows the `detail` text it is given (a made-up error) and nothing when given none. Record the failing output.
- [x] Green: `frontend/src/App.jsx`, `frontend/src/ErrorMessage.jsx` (`data-testid="error-message"`, announced to screen readers), `frontend/src/main.jsx`, and `frontend/src/styles.css` holding every style (no framework, no UI kit, no TypeScript).
- [x] Refactor while green.

### Step 8: Environment and build configuration
- [x] Run `make verify` and make it pass from a clean state: ruff, backend tests, frontend tests, frontend build (NFR4.4).
- [x] Start both servers once and check the page shows "API connected" through the Vite proxy; stop only the processes this step started.

### Step 9: Documentation and traceability
- [x] Write `code-summary.md`, `source-manifest.json` and `traceability.json`.
- [x] Tick the boxes in this plan as steps finish.

## Story and rule traceability

| Item | Plan steps |
|---|---|
| US4.2, AC4.2.1 (badge says "API connected") | Steps 4, 6 |
| AC4.2.2 (badge says "API not reachable") | Step 6 |
| BR1.1 health answers ok | Step 4 |
| BR1.2, BR1.3, BR1.4 badge states and one check | Step 6 |
| BR1.5 error shape, `/api` prefix, detail shown | Steps 5, 7 |
| NFR2.1, NFR2.2, NFR2.3, NFR2.4 | Steps 4, 5 |
| NFR4.3, NFR4.5, NFR4.6 | Step 6 |
| NFR4.4 | Steps 1, 8 |
| NFR4.7 | Step 4 |
| NFR6.1, NFR6.2, NFR6.3 | Steps 1, 3, 4 |

## Sources

- `functional-spec.md`, `rules.md` and `entities.md` of this Unit (functional-design): BR1.1 to BR1.5, no entities
- `performance-design.md` and `security-design.md` of this Unit (nfr-design): the 2 second limit, the error handlers, the `/api` prefix check
- `contract-summary.md` (contract-design): `GET /api/health`
- `unit-of-work.md` (units-generation): U1 and US4.2
- `requirements.md` (requirements-analysis): FR and NFR IDs
- `docs/technical-environment.md`: stack, layout, Makefile commands, prohibited tools
- the Testing Contract (TDD, Minimal strategy, workshop scope)

## Assumptions & Open Questions

None for data: this plan adds no table, field or column. Two environment facts are noted, neither a decision for the person:
- This machine has Python 3.14 and Node 22; the documents ask for Python 3.12 or later (met) and Node 24. The build uses what is installed, and `make verify` reports any real incompatibility.

## Testing Contract

```json
{
  "version": 1,
  "methodology": "tdd",
  "source": "team",
  "ordering": "Write a failing test for each behaviour first, then the code that makes it pass, and never change an existing assertion to make a test pass.",
  "scope": "workshop",
  "test_strategy": "minimal",
  "project_type": "greenfield",
  "applicable_notes": [
    {
      "layer": "org",
      "text": "We treat tests as a first-class deliverable in every Bolt. The specific\nmethodology (TDD, BDD, ATDD, or classic test-after) is affirmed at\npractices-discovery and recorded in `team.md` under this heading with explicit\n`Methodology` and `Ordering` fields; Code Generation resolves those fields\nindependently from coverage, tooling, and scope notes.\n\nWhen no posture has been affirmed, our default per scope is:\n- **Methodology**: test-after\n- **Ordering**: implement each applicable testable layer, then write and run\n  that layer's tests.\n- `mvp`, `enterprise`, `feature`, `infra` add an 80% line-coverage\n  floor and CI execution before merge.\n- `bugfix`, `security-patch` add a targeted regression for the specific\n  bug/vulnerability and require the existing suite to remain green.\n- `express` uses the Minimal strategy: requirement-driven unit tests (one per\n  requirement, with a happy-path floor per component); existing tests remain\n  green.\n- `poc`, `refactor`, `workshop`, `classic` add no extra new-test floor and require the\n  existing suite to remain green.\n\nThe active `Test Strategy` still applies in every scope and determines test\nvolume/types. Scope floors are additive; they never reduce or replace the\nselected strategy.\n\nBuild and Test verifies defined coverage floors and affirmed quality targets;\nthey may not be weakened to make a step pass.\n\nAffirm a stricter posture in `team.md` if the team commits to one."
    },
    {
      "layer": "team",
      "text": "- **Methodology**: tdd\n- **Ordering**: Write a failing test for each behaviour first, then the code that makes it pass, and never change an existing assertion to make a test pass.\n- **Methodology evidence**: docs/technical-environment.md, Rules: \"Write the test first for every behaviour. Never change an existing assertion to make a test pass.\"\n- Backend tests use pytest (with httpx); frontend tests use Vitest and Testing Library.\n- Lint with ruff for the backend.\n- `make verify` is the single check: ruff, backend tests, frontend tests, and the frontend build.\n- The no-overlap booking rule needs a test that proves the database rejects an overlapping insert, not only a Python pre-check.\n- The org.md workshop-scope default adds no extra new-test floor; the existing suite must stay green."
    }
  ],
  "obligations": {
    "strategy": "minimal",
    "strategy_volume": [
      "One verifiable test per requirement at the narrowest effective level.",
      "At least one happy-path unit test per component.",
      "Unit tests are the default; a bugfix/security scope floor may require an integration or E2E regression when that is the narrowest level that reproduces the defect."
    ],
    "scope_floor": [
      "Keep the existing test suite green.",
      "This scope adds no extra new-test floor beyond the selected test strategy."
    ],
    "combination_rule": "Apply every selected-strategy obligation and every scope-floor obligation; neither replaces the other, and a targeted scope regression may add the narrowest necessary test type beyond the strategy default."
  },
  "plan_profile": {
    "methodology": "tdd",
    "runner_step": "Bootstrap the minimal test runner/configuration and record the exact unit-scoped command.",
    "runner_ready_before_first_test": true,
    "testable_layers": [
      "Data model / database behavior",
      "Repository / data access",
      "Business logic",
      "API / endpoint",
      "Frontend behavior"
    ],
    "steps": [
      "Project structure and production configuration skeleton.",
      "Bootstrap the minimal test runner/configuration and record the exact unit-scoped command.",
      "Data model / database behavior - Red: write the failing tests and record the failing command output.",
      "Data model / database behavior - Green: implement only enough behavior to pass.",
      "Data model / database behavior - Refactor: improve the implementation while tests stay green.",
      "Repository / data access - Red: write the failing tests and record the failing command output.",
      "Repository / data access - Green: implement only enough behavior to pass.",
      "Repository / data access - Refactor: improve the implementation while tests stay green.",
      "Business logic - Red: write the failing tests and record the failing command output.",
      "Business logic - Green: implement only enough behavior to pass.",
      "Business logic - Refactor: improve the implementation while tests stay green.",
      "API / endpoint - Red: write the failing tests and record the failing command output.",
      "API / endpoint - Green: implement only enough behavior to pass.",
      "API / endpoint - Refactor: improve the implementation while tests stay green.",
      "Frontend behavior - Red: write the failing tests and record the failing command output.",
      "Frontend behavior - Green: implement only enough behavior to pass.",
      "Frontend behavior - Refactor: improve the implementation while tests stay green.",
      "Environment/build configuration.",
      "Documentation and traceability."
    ]
  },
  "input_sha256": "sha256:b35ebb16257d2fc77c3e835c3e4b95ab139e6607468dbb8768607c1f293fe4eb",
  "contract_sha256": "sha256:19bf44c0a650bc1e54b67db2102599dddc725578ea502d799826bb243c1e2cbe"
}
```
