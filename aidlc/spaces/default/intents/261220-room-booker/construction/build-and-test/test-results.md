# Test Results

Run on 2026-12-21 from the project root.

## Build

| Command | Exit | Result |
|---|---|---|
| `make verify` (also run by the unit checkpoint for u4-my-bookings) | 0 | ruff: All checks passed; backend 69 passed, 1 skipped; frontend 44 passed in 13 files; Vite build done (44 modules, `dist/index.html`, 2.98 kB CSS, 156.75 kB JS) |

## Unit test commands (each distinct command once)

| Unit | Command | Result |
|---|---|---|
| u1-skeleton | `backend/.venv/bin/python -m pytest backend/tests/test_db.py backend/tests/test_health.py backend/tests/test_errors.py backend/tests/test_routes.py` | 9 passed |
| u2-rooms | `backend/.venv/bin/python -m pytest backend/tests/test_rooms_db.py backend/tests/test_rooms_api.py` | 13 passed |
| u3-booking | `backend/.venv/bin/python -m pytest backend/tests/test_bookings_db.py backend/tests/test_bookings_api.py backend/tests/test_bookings_postgres.py` | 21 passed, 1 skipped |
| u4-my-bookings | `backend/.venv/bin/python -m pytest backend/tests/test_my_bookings_db.py backend/tests/test_my_bookings_api.py` | 26 passed |
| all units, frontend | `npm --prefix frontend run test -- --run` (the units' scoped frontend commands name subsets of these 13 files, so the full run is the one run of each) | 44 passed |

Totals: 69 backend passed + 1 skipped (9 + 13 + 21 + 26 = 69), 44 frontend passed, 0 failed.

## Skipped

- `test_bookings_postgres.py::test_postgres_refuses_two_slot_rows_for_one_room_and_half_hour` skips itself: no `psycopg` and no `TEST_POSTGRES_URL` here. It has never run.

## Failures

None.

## Coverage

No coverage floor is set in this scope (workshop adds none) and no coverage run was made.

## Where browser behaviour was checked

All frontend tests run in Vitest with jsdom (a DOM emulator), not in a real browser engine. They are integration-level evidence for page behaviour. No live check through the Vite proxy was made.

## Target Verification Matrix

The finalized matrix is in `build-and-test-summary.md`.

## Sources

- `unit-test-instructions.md` of each Unit (code-generation): the commands run above
- `code-summary.md` of each Unit (code-generation): the expected counts
- `code-generation-plan.md` of each Unit: the Testing Contract

## Assumptions & Open Questions

- [open] The PostgreSQL overlap test has never run; no step in the plan runs it yet.
