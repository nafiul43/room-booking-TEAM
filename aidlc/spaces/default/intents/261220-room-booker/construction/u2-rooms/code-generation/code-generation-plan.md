# Code Generation Plan: u2-rooms

## Summary

- Builds: creating and listing rooms (API, database table and page) and the name field that is sent as `X-User`
- Touches: `backend/roombooker/db.py` and `api.py`, new backend tests, and in `frontend/src/` the Rooms section, name field, a small request helper, `App.jsx` and `styles.css`
- Tests: about 22 small tests written first (TDD): 12 backend with pytest and httpx, 10 frontend with Vitest and Testing Library

This Unit adds one table, `room`, with the columns `id`, `name` and `capacity`, and one unique index on the folded name. All are named in `entities.md` and asked for by FR1.1 and FR1.2 and BR2.3; the plan adds no other table, column or index.

## Method

Test-driven, as the team affirmed: for each behaviour a failing test is written first and its failing output recorded, then the least code that passes, then a clean-up while green. No existing assertion is ever changed to make a test pass; the u1-skeleton tests must stay green. Every command runs from the project root.

## Steps

### Step 1: Project structure and production configuration skeleton
- [x] No new folders or dependencies are needed: the runner, `make verify` and the Vite proxy exist from u1-skeleton. Confirm `make verify` is green before the first test (the starting point).

### Step 2: Test runner readiness
- [x] Record the unit-scoped commands in `unit-test-instructions.md` (already written before approval) and confirm both run: the backend command with the new test files empty of tests, the frontend command likewise.

### Step 3: Data model and data access: the `room` table (Store). Red, Green, Refactor
Implements NFR6.4, NFR6.5, NFR2.6, BR2.3, BR2.4, BR2.5.
- [x] Red: `backend/tests/test_rooms_db.py` fails:
  - starting the Store creates the `room` table and the index, and doing it twice is harmless;
  - a room is saved with its trimmed name and returned with `id`, `name` and `capacity`;
  - rooms are listed in name order ignoring capitals A to Z;
  - inserting "Orchid" and then "orchid" straight into the database fails with a duplicate-name error (the database rejects it, not only a Python check);
  - a name with quotes and SQL words is saved and read back unchanged.
  Record the failing output.
- [x] Green: in `backend/roombooker/db.py`: `init_db()` (creates `room` and the unique index on the A-to-Z-folded name, `CREATE ... IF NOT EXISTS`), `create_room(name, capacity)`, `list_rooms()`, and a `DuplicateRoomName` error raised when the database rule rejects an insert. Values are passed as bound parameters; the fold expression lives in one helper used by the index, the duplicate look and the list order. SQLite only in this Unit.
- [x] Refactor while green.

### Step 4: Business logic: room checks (Api). Red, Green, Refactor
Implements BR2.1, BR2.2, NFR2.5.
- [x] Red: `backend/tests/test_rooms_api.py` (first part) fails: a blank or spaces-only name is refused with 400 "Room name is required."; a capacity that is missing, 0, 8.5, "8", true, null or above 2147483647 is refused with 400 "Capacity must be a whole number from 1 to 2147483647." and nothing is saved. Record the failing output.
- [x] Green: in `backend/roombooker/api.py`, a check function used by the create route; the body is read as plain JSON so these refusals are 400 and never the framework's 422.
- [x] Refactor while green.

### Step 5: API / endpoint: create and list rooms. Red, Green, Refactor
Implements BR2.3, BR2.4, BR2.5, NFR2.7, NFR4.9 (the same name at once saves one room), NFR4.10, the contract for `/api/v1/rooms`.
- [x] Red: `backend/tests/test_rooms_api.py` (second part) fails: `POST /api/v1/rooms` answers 201 with `id`, `name` and `capacity` and the room then appears in `GET /api/v1/rooms`; a second "orchid" answers 409 `A room named "orchid" already exists.`; the list is `[]` with no rooms and holds all 25 when 25 exist; a broken `X-User` such as `%E4%` still answers 200 on the list; a name sent percent-encoded is read back decoded by the `X-User` reader; two threads creating the same new name at once save exactly one room and one gets 409. Record the failing output.
- [x] Green: the two routes, the `X-User` reader (percent-decodes, a malformed value means no name), the API looking first and mapping `DuplicateRoomName` to the same 409, and the Store started when the API starts.
- [x] Refactor while green.

### Step 6: Frontend behavior: request helper and name field. Red, Green, Refactor
Implements BR2.6, BR2.7, AC4.1.1, AC4.1.2.
- [x] Red: `frontend/src/NameField.test.jsx` and `frontend/src/api.test.js` fail: typing a name saves it in the browser and a reload fills it; clearing it removes it; every request sends `X-User` percent-encoded when a name exists and none when it does not; the name check answers no when empty and then shows "Enter your name first" and moves focus to the field. Record the failing output.
- [x] Green: `frontend/src/api.js` (request helper that adds `X-User` and turns an error answer into its `detail` text), `frontend/src/nameStore.js`, `frontend/src/NameField.jsx` (`data-testid="name-field"`).
- [x] Refactor while green.

### Step 7: Frontend behavior: Rooms section. Red, Green, Refactor
Implements BR2.5, BR2.8, NFR4.8, AC1.1.1 to AC1.2.2.
- [x] Red: `frontend/src/RoomList.test.jsx`, `frontend/src/RoomForm.test.jsx` and `frontend/src/RoomsSection.test.jsx` fail, with `fetch` faked: the list shows loading, then a table of name and capacity, or "No rooms yet. Add the first room below." when empty, or "Could not load rooms: <detail>" with Try again on failure; the form shows "Adding..." while waiting, clears and says "Added <name>." on 201 and reloads the list, and on a refusal shows the `detail` with role "alert", keeps what was typed and moves focus to the name or capacity field. Record the failing output.
- [x] Green: `frontend/src/RoomList.jsx`, `RoomForm.jsx`, `RoomsSection.jsx` (uses the shared `ErrorMessage` from u1-skeleton), `App.jsx` places the name field in the header and the Rooms section under its heading, and `styles.css` holds all new styles (no framework, no UI kit, no TypeScript). The existing `App.test.jsx` assertions stay as they are; only its fetch fake may be extended so the rooms request is answered.
- [x] Refactor while green.

### Step 8: Environment and build configuration
- [x] Run `make verify` from a clean state: ruff, backend tests, frontend tests, frontend build.
- [ ] Start both servers once, add a room through the page's proxy path and list it back, with a fresh SQLite file; stop only the processes this step started.

### Step 9: Documentation and traceability
- [x] Write `code-summary.md`, `source-manifest.json` and `traceability.json`.
- [ ] Tick the boxes in this plan as steps finish.

## Story and rule traceability

| Item | Plan steps |
|---|---|
| US1.1, AC1.1.1 (room saved and listed) | Steps 3, 5, 7 |
| AC1.1.2 (duplicate refused) | Steps 3, 5 |
| AC1.1.3 (blank name or bad capacity refused, typed values kept) | Steps 4, 7 |
| US1.2, AC1.2.1 and AC1.2.2 (list and empty state) | Steps 5, 7 |
| US4.1, AC4.1.1 (name sent as X-User), AC4.1.2 (name first) | Step 6 |
| BR2.1, BR2.2 | Step 4 |
| BR2.3, BR2.4, BR2.5 | Steps 3, 5, 7 |
| BR2.6, BR2.7 | Step 6 |
| BR2.8 | Step 7 |
| NFR2.5, NFR2.6, NFR2.7 | Steps 3, 4, 5 |
| NFR4.4 | Steps 2, 8 |
| NFR4.8, NFR4.10 | Steps 5, 7 |
| NFR6.4, NFR6.5 | Step 3 |

## Sources

- `functional-spec.md`, `rules.md` and `entities.md` of this Unit (functional-design): BR2.1 to BR2.8, the Room entity
- `performance-design.md` and `security-design.md` of this Unit (nfr-design): input checks, bound parameters, the `X-User` reader, the fold expression
- `contract-summary.md` (contract-design): `POST` and `GET /api/v1/rooms`
- `unit-of-work.md` (units-generation): U2
- `requirements.md` (requirements-analysis): FR and NFR IDs
- `docs/technical-environment.md`: stack, layout, prohibited tools
- the Testing Contract (TDD, Minimal strategy, workshop scope)

## Assumptions & Open Questions

None for data: the one table, its three columns and its one index are all named in the design. Open item carried from the NFR requirements: the PostgreSQL run of the `room` table and its index is not in any planned check, so this Unit is verified on SQLite only.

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
