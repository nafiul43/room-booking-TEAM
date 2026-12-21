# Code Generation Plan: u4-my-bookings

## Summary

- Builds: seeing your own bookings and cancelling one, and removing a room (API, database upgrade and the My bookings section and Remove button on the page), with a confirmation before either
- Touches: `backend/roombooker/db.py` and `api.py`, new backend tests, `contract-summary.md` (count wording, the 503 on room removal), and in `frontend/src/` a My bookings section, a shared confirmation dialog, a Remove button on rooms, `api.js`, `App.jsx` and `styles.css`
- Tests: about 35 small tests written first (TDD): about 22 backend with pytest and httpx, about 13 frontend with Vitest and Testing Library

This Unit adds one column, `removed_at`, to the `room` table and swaps the room name unique index for one that covers only rooms not removed (BR4.7, BR4.11). It adds no other table or index.

## Method

Test-driven, as the team affirmed: for each behaviour a failing test is written first and its failing output recorded, then the least code that passes, then a clean-up while green. No existing assertion is ever changed to make a test pass; the u1-skeleton, u2-rooms and u3-booking tests must stay green (only fetch fakes and fixtures may be extended). Every command runs from the project root.

## Steps

### Step 1: Project structure and production configuration skeleton
- [x] No new folders are needed: the runner, `make verify` and the Vite proxy exist. Confirm `make verify` is green before the first test.

### Step 2: Test runner readiness
- [x] Record the unit-scoped commands in `unit-test-instructions.md` (already written before approval) and confirm both run with the new test files empty of tests.

### Step 3: Data model and data access (Store). Red, Green, Refactor
Implements NFR1.7, NFR1.8, NFR1.9, NFR1.10, NFR6.7, BR4.3, BR4.5, BR4.6, BR4.7, BR4.8, BR4.11.
- [x] Red: `backend/tests/test_my_bookings_db.py` fails:
  - starting the Store on a database made by the earlier version adds `removed_at` and swaps the unique index; starting twice is harmless; existing rooms and bookings are unchanged; a fresh database gets the same column and partial index (the stored index SQL mentions `removed_at`);
  - listing a person's bookings finds names ignoring A to Z capitals and edge spaces, leaves out bookings that have ended and other people's, and orders by start then id;
  - cancelling deletes the booking and its slot rows, and the same half-hours can be booked again; a missing id, another person's booking and an ended booking each delete nothing and say which refusal applies;
  - removing a room deletes its unended bookings (including one in progress) and keeps ended ones, sets `removed_at`, and removes nothing when the room is missing or already removed;
  - removed rooms are left out of the room list, the lookup and the taken-name check, and a new room may take a removed room's name;
  - creating a booking re-reads the room inside its write turn, so a room removed a moment before refuses it; a cancel or removal with a write held open and `BOOKING_BUSY_SECONDS` a fraction of a second raises the busy error and changes nothing;
  - a removal step that fails half-way (a forced error after the booking delete) leaves both the bookings and the room unchanged;
  - the count of upcoming bookings per room is the number of bookings whose end is later than now, from all people.
  Record the failing output.
- [x] Green: in `backend/roombooker/db.py` only: the start-up upgrade inside `start_store()` (check the column with `PRAGMA table_info`, read the index SQL from `sqlite_master`, swap inside one write turn; run after table creation; a busy write turn at start-up fails loudly and keeps the old index), `list_bookings_for`, `cancel_booking`, `remove_room`, `upcoming_bookings` counts in `list_rooms`, removed-room filters in `get_room`, `list_rooms` and `room_name_taken`, and the room re-read in `create_booking`. Bound parameters only. The write turn and the 5 second wait are the ones booking already uses.
- [x] Refactor while green.

### Step 4: Business logic: owner and name checks (Api). Red, Green, Refactor
Implements BR4.1, BR4.4, NFR2.12, NFR2.13, NFR2.14.
- [x] Red: `backend/tests/test_my_bookings_api.py` (first part) fails, one test per refusal with the exact `detail` and nothing changed: no name on list and on cancel (400 "Enter your name first."); a cancel id that is not a whole number or has no booking (404 "Booking not found."); another person's booking (403 "You can only cancel your own bookings."); an ended booking (404 "That booking has already ended."); the owner check comes before the ended check; values with quote characters and SQL words in the name and the id. Record the failing output.
- [x] Green: in `backend/roombooker/api.py`, the name trim and the order of checks, with fixed sentences through `HTTPException` so every refusal is JSON `{"detail": ...}`.
- [x] Refactor while green.

### Step 5: API / endpoint: list, cancel, remove. Red, Green, Refactor
Implements BR4.2, BR4.5, BR4.6, BR4.7, BR4.8, NFR2.15, NFR2.16, the contract for `GET /api/v1/bookings`, `DELETE /api/v1/bookings/{id}` and `DELETE /api/v1/rooms/{id}`.
- [x] Red: `backend/tests/test_my_bookings_api.py` (second part) fails: the list answers 200 with `id`, `room_id`, `room_name`, `user_name`, `start`, `end`, an empty list is 200; cancel answers 204 and the half-hours can be booked again; remove answers 204, cancels unended bookings and keeps ended ones, a second remove is 404 "Room not found."; the room list carries `upcoming_bookings` and nothing else about bookings; a booking made for a removed room is 404 "Room not found."; a held write gives 503 `The system is busy. Please try again.` on cancel and on remove; each cancel and each removal writes one log line with ids and times and no names (the cancel line carries the booking id, the removal line the room id and the count cancelled, a busy line carries the same id). Record the failing output.
- [x] Green: the three routes, mapping the busy error to 503, the log lines, and `contract-summary.md` updated: `upcoming_bookings` counts bookings whose end is later than now, and the 503 is listed on `DELETE /api/v1/rooms/{id}`.
- [x] Refactor while green.

### Step 6: Frontend behavior: My bookings, confirmation, Remove. Red, Green, Refactor
Implements BR4.9, BR4.10, NFR4.12, AC1.3.1 to AC1.3.3, AC3.1.1 to AC3.2.3.
- [x] Red: `frontend/src/ConfirmDialog.test.jsx`, `MyBookingsSection.test.jsx`, and additions in `RoomList.test.jsx` and `App.test.jsx` fail, with `fetch` faked:
  - dialog: opens with the given text, confirm and Keep buttons, focus moves in and back to the opening button, Escape closes it, nothing is sent until confirm;
  - My bookings: no name shows "Enter your name to see your bookings." and sends nothing; loading is shown; an empty list shows "You have no upcoming bookings."; a list shows room, day, start and end with a Cancel button on each row; Cancel asks "Cancel your booking of <room> on <day>, <start> to <end>?" and after confirm sends the cancel and reads the list again; a refusal shows its detail with role "alert" in the section; an unreachable API shows "API not reachable"; the list is read again when the name changes;
  - Remove: each room has a Remove button; the dialog reads "Remove <room>? <n> upcoming bookings will be cancelled. Past bookings are kept as history." (singular for one, the cancelling sentence left out for none); confirm sends the removal and reloads rooms and bookings; a refusal shows its detail.
  Record the failing output.
- [x] Green: `frontend/src/ConfirmDialog.jsx`, `MyBookingsSection.jsx`, the Remove button in `RoomList.jsx`, `api.js` gains the delete call, `App.jsx` places the section and reloads after a booking, cancel or removal, and `styles.css` holds all new styles (no framework, no UI kit, no TypeScript). Existing assertions stay as they are.
- [x] Refactor while green.

### Step 7: Environment and build configuration
- [x] Run `make verify` from a clean state: ruff, backend tests, frontend tests, frontend build.

### Step 8: Documentation and traceability
- [ ] Write `code-summary.md`, `source-manifest.json` (individual file paths) and `traceability.json`.
- [ ] Tick the boxes in this plan as steps finish.

## Story and rule traceability

| Item | Plan steps |
|---|---|
| US1.3, AC1.3.1 to AC1.3.3 (remove a room, count shown, confirm) | Steps 3, 5, 6 |
| US3.1, AC3.1.1, AC3.1.2 (my bookings, empty state) | Steps 3, 5, 6 |
| US3.2, AC3.2.1 to AC3.2.3 (cancel, owner only, ended) | Steps 3, 4, 5, 6 |
| BR4.1, BR4.4 | Step 4 |
| BR4.2, BR4.8 | Steps 3, 5 |
| BR4.3 | Steps 3, 4 |
| BR4.5, BR4.6, BR4.7 | Steps 3, 5 |
| BR4.9, BR4.10 | Step 6 |
| BR4.11 | Step 3 |
| NFR1.7, NFR1.8, NFR1.9, NFR1.10 | Steps 3, 5 |
| NFR2.12, NFR2.13, NFR2.14 | Steps 4, 5 |
| NFR2.15, NFR2.16 | Step 5 |
| NFR4.12 | Step 6 |
| NFR6.7 | Step 3 |

## Sources

- `functional-spec.md`, `rules.md` and `entities.md` of this Unit (functional-design): BR4.1 to BR4.11, the room's removed-at column
- `performance-design.md` and `security-design.md` of this Unit (nfr-design): the single delete, the one-step removal, the write turn, bound parameters, the order of checks
- `contract-summary.md` (contract-design): the U4 routes and the room count
- `unit-of-work.md` (units-generation): U4
- `requirements.md` (requirements-analysis): FR and NFR IDs
- `docs/technical-environment.md`: stack, layout, prohibited tools
- the Testing Contract (TDD, Minimal strategy, workshop scope)

## Assumptions & Open Questions

- [assumption] The four minor review notes (the room re-read needs a test, a mid-step failure test for the removal, which id a busy log line carries, how to tell the old index from the new) are covered by Steps 3 and 5 above.
- [open] NOT MET against Bolt 3's Definition of Done: the upgrade and the whole API are SQLite only; PostgreSQL has no owning Unit and no place where it runs (no PostgreSQL or driver here, no CI service named). It must be placed in Build and Test or Operation, or the gap accepted.
- [accepted] The count in the remove dialog is read when the room list was last loaded and can be a little stale at confirm.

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
