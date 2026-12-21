# Code Generation Plan: u3-booking

## Summary

- Builds: booking a room (API, database tables and the Book a room section on the page), with the database refusing any overlap and a clear 409 message
- Touches: `backend/roombooker/db.py` and `api.py`, new backend tests, `contract-summary.md` (adds the 503 answer), and in `frontend/src/` the Book a room section, a small time-options helper, `App.jsx` and `styles.css`
- Tests: about 30 small tests written first (TDD): about 20 backend with pytest and httpx, about 10 frontend with Vitest and Testing Library, plus one PostgreSQL overlap test that skips itself here

This Unit adds two tables: `booking` (`id`, `room_id`, `user_name`, `start`, `"end"`) and `booking_slot` (`room_id`, `slot_start`, `booking_id`, unique on `room_id` and `slot_start`), as named in `entities.md`. It adds no other table, column or index.

## Method

Test-driven, as the team affirmed: for each behaviour a failing test is written first and its failing output recorded, then the least code that passes, then a clean-up while green. No existing assertion is ever changed to make a test pass; the u1-skeleton and u2-rooms tests must stay green. Every command runs from the project root.

## Steps

### Step 1: Project structure and production configuration skeleton
- [x] No new folders are needed: the runner, `make verify` and the Vite proxy exist. Confirm `make verify` is green before the first test.

### Step 2: Test runner readiness
- [x] Record the unit-scoped commands in `unit-test-instructions.md` (already written before approval) and confirm both run with the new test files empty of tests.

### Step 3: Data model and data access: the booking tables (Store). Red, Green, Refactor
Implements NFR1.1, NFR1.3, NFR1.4, NFR1.5, NFR2.9, NFR6.6, BR3.8, BR3.12.
- [x] Red: `backend/tests/test_bookings_db.py` fails:
  - starting the Store creates `booking` and `booking_slot` (twice is harmless) and turns foreign keys on for every connection;
  - a booking is saved with one slot row per half-hour, and touching bookings (10:00 to 11:00 then 11:00 to 12:00) are both saved;
  - an overlapping booking is refused with an overlap error and nothing of it stays (both tables checked);
  - two slot rows with the same room and half-hour inserted straight into the database make the second fail;
  - deleting a booking removes its slots and the same half-hours can be booked again;
  - a room that still has a booking cannot be deleted;
  - with a write held open on a second connection and `BOOKING_BUSY_SECONDS` set to a fraction of a second, saving raises the busy error;
  - values with quotes and SQL words are saved and read back unchanged.
  Record the failing output.
- [x] Green: in `backend/roombooker/db.py`: tables created in `init_db()` (`IF NOT EXISTS`, WAL mode on SQLite, foreign keys on each connection), `create_booking(...)` (own `BEGIN IMMEDIATE` on SQLite, slots inserted in ascending order, one transaction), the clash read after the rollback, `BookingOverlap` and `StoreBusy` errors, `BOOKING_BUSY_SECONDS` setting (default 5). Bound parameters only; `"end"` quoted.
- [x] Refactor while green.

### Step 4: Business logic: booking checks (Api). Red, Green, Refactor
Implements BR3.1 to BR3.7, NFR2.8, NFR3.1.
- [x] Red: `backend/tests/test_bookings_api.py` (first part) fails, one test per refusal, each checking the exact `detail` and that nothing is saved: no name; room missing or not a whole number; room not found (404); times missing, with a space instead of T, with Z or an offset, with non-zero seconds; different days; Saturday; before 08:00; after 18:00; minutes not 00 or 30; end not after start; start in the past; values with quote characters. Record the failing output.
- [x] Green: in `backend/roombooker/api.py`, one check function used by a plain `def` route; the body is read as plain JSON so refusals are 400, never 422.
- [x] Refactor while green.

### Step 5: API / endpoint: book a room. Red, Green, Refactor
Implements BR3.8, BR3.9, BR3.10, NFR1.2, NFR1.5, NFR2.10, NFR2.11, the contract for `POST /api/v1/bookings`.
- [x] Red: `backend/tests/test_bookings_api.py` (second part) fails: a valid booking answers 201 with `id`, `room_id`, `room_name`, `user_name`, `start`, `end`; the overlapping request answers 409 `<room> is already booked from <start> to <end> on <day>.` with no user name in it; a touching booking is 201; a vanished clash gives the "just booked" 409; two parallel overlapping requests give one 201 and one 409; a held write gives 503 `The system is busy. Please try again.` and one log line with the room id. Record the failing output.
- [x] Green: the route, mapping `BookingOverlap` to 409 and `StoreBusy` to 503 (any other database error stays the fixed 500 sentence), the log line, and `contract-summary.md` updated to list the 503 and the unchanged other answers.
- [x] Refactor while green.

### Step 6: PostgreSQL overlap test (written, self-skipping)
Implements the Q2 = A choice of the functional design.
- [x] Write `backend/tests/test_bookings_postgres.py`: the same unique-pair test, skipped unless the `psycopg` extra is importable and `TEST_POSTGRES_URL` is set. Declare `psycopg` as an optional extra in `backend/pyproject.toml`; do not install it. Record that it skips here. This does not meet Bolt 3's PostgreSQL clause (see Assumptions).

### Step 7: Frontend behavior: Book a room section. Red, Green, Refactor
Implements BR3.11, NFR4.11, AC2.1.1 to AC2.2.3, AC4.1.2.
- [x] Red: `frontend/src/bookingTimes.test.js` and `frontend/src/BookingForm.test.jsx` (and `BookingSection.test.jsx`) fail, with `fetch` faked: start list 08:00 to 17:30 and end list 08:30 to 18:00 in half hours, the end list only after the start; a weekend date shows the hint and disables Book; no rooms disables the form with "Add a room first."; no name shows "Enter your name first", moves focus to the name field and sends nothing; the button reads "Booking..." and is disabled while waiting; a 201 says "Booked <room>, <day> <start> to <end>."; a 409 shows the conflict alert with the detail and keeps the picked values; any other refusal shows the detail with role "alert"; the times sent have no time zone. Record the failing output.
- [x] Green: `frontend/src/bookingTimes.js`, `BookingForm.jsx`, `BookingSection.jsx` (uses the shared `ErrorMessage` and `api.js`), `App.jsx` places the section under its heading, and `styles.css` holds all new styles (no framework, no UI kit, no TypeScript). Existing assertions stay as they are; only fetch fakes may be extended.
- [x] Refactor while green.

### Step 8: Environment and build configuration
- [x] Run `make verify` from a clean state: ruff, backend tests, frontend tests, frontend build.

### Step 9: Documentation and traceability
- [ ] Write `code-summary.md`, `source-manifest.json` (individual file paths) and `traceability.json`.
- [ ] Tick the boxes in this plan as steps finish.

## Story and rule traceability

| Item | Plan steps |
|---|---|
| US2.1, AC2.1.1 (booking saved) | Steps 3, 5, 7 |
| AC2.1.2 to AC2.1.4 (days, hours, half hours) | Steps 4, 7 |
| AC2.1.5 (bad room, order, past) | Step 4 |
| US2.2, AC2.2.1 to AC2.2.3 (overlap refused with the taken time, touching allowed) | Steps 3, 5, 7 |
| AC2.2.4 (database refuses an overlap, at the slot level) | Steps 3, 6 |
| AC4.1.2 (name first) | Steps 4, 7 |
| BR3.1 to BR3.7 | Step 4 |
| BR3.8, BR3.12 | Step 3 |
| BR3.9, BR3.10 | Step 5 |
| BR3.11 | Step 7 |
| NFR1.1, NFR1.3, NFR1.4 | Step 3 |
| NFR1.2, NFR1.5 | Steps 3, 5 |
| NFR1.6 | Steps 3, 4 |
| NFR2.8, NFR2.9, NFR2.10, NFR2.11, NFR3.1 | Steps 3, 4, 5 |
| NFR4.4 | Steps 2, 8 |
| NFR4.11 | Step 7 |
| NFR6.6 | Step 3 |

## Sources

- `functional-spec.md`, `rules.md` and `entities.md` of this Unit (functional-design): BR3.1 to BR3.12, the Booking and BookingSlot entities
- `performance-design.md` and `security-design.md` of this Unit (nfr-design): one-transaction save, bound parameters, error shapes; with `reliability-design.md` for the write turn and the 503
- `contract-summary.md` (contract-design): `POST /api/v1/bookings`
- `unit-of-work.md` (units-generation): U3
- `requirements.md` (requirements-analysis): FR and NFR IDs
- `docs/technical-environment.md`: stack, layout, prohibited tools
- the Testing Contract (TDD, Minimal strategy, workshop scope)

## Assumptions & Open Questions

- [assumption] A booking is refused the moment its room has bookings and someone deletes the room, because foreign keys have no ON DELETE action on the room link; the u4 design decides how removing a room treats its bookings.
- [open] NOT MET against Bolt 3's Definition of Done: the PostgreSQL overlap test is written (Step 6) but has no place where it runs: no PostgreSQL or driver here, and CI names no PostgreSQL service. It must be added to Operation or the gap accepted.
- [open] Store's PostgreSQL support for running the API on PostgreSQL has no Unit yet.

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
