# Build and Test Summary

## Overall status

- Build: success (`make verify`, exit 0).
- Tests: 69 backend passed, 1 skipped (PostgreSQL, cannot run here); 44 frontend passed; 0 failed.
- Test types generated (Minimal strategy): build instructions only; unit tests are per Unit. No integration, performance or security instruction files are written at this strategy.
- Prerequisites: Python 3.12 or later, Node and npm, `make setup`. See `build-instructions.md`.

## Coverage expectations

No coverage floor is set for the project or any Unit in this scope. Each Unit's behavioural targets are in the matrix below.

## Target Verification Matrix

Every row is a measurable target from the Units' `nfr-requirements` files. "Tests" means the test file named. Page behaviour was checked in Vitest with jsdom (a DOM emulator), not in a real browser.

| Target ID | Source | Expected | Actual | Evidence | Owning Stage | Verdict |
|---|---|---|---|---|---|---|
| NFR2.1 | u1 security-requirements | Errors are JSON `detail`, no stack trace | Met | `test_errors.py` (3 tests) | code-generation u1 | Met |
| NFR2.2 | u1 security-requirements | Every route starts with `/api` | Met | `test_routes.py` | code-generation u1 | Met |
| NFR6.1 | u1 reliability-requirements | No connection string or secret in code | Met | search of `backend/roombooker` finds only the `DATABASE_URL` variable name and the SQLite default | code-generation u1 | Met |
| NFR2.3 | u1 security-requirements | Health needs no name, shows no data | Met | `test_health.py` | code-generation u1 | Met |
| NFR4.5 | u1 reliability-requirements | "API not reachable", never blank | Met in jsdom | `ApiBadge.test.jsx` | code-generation u1 | Met |
| NFR4.6 | u1 reliability-requirements | One health request per load, no retry | Met in jsdom | `ApiBadge.test.jsx` | code-generation u1 | Met |
| NFR6.3 | u1 reliability-requirements | No `DATABASE_URL` means SQLite | Met | `test_db.py` | code-generation u1 | Met |
| NFR4.7 | u1 observability-requirements | `GET /api/health` is the single health check | Met | `test_health.py` | code-generation u1 | Met |
| NFR2.4 | u1 observability-requirements | The server's own request log stays on | Met by inspection | no code or `Makefile` command turns the access log off; no test | code-generation u1 | Met |
| NFR4.3 | u1 performance-requirements | "API not reachable" after 2 seconds with no answer | Met in jsdom | `ApiBadge.test.jsx` (aborts after 2 seconds) | code-generation u1 | Met |
| NFR4.4 | u1 performance-requirements | `make verify` needs no manual step | Met | `make verify` run twice, exit 0 | build-and-test | Met |
| NFR6.2 | u1 scalability-requirements | Health does no database work | Met | `test_health.py::test_health_uses_no_database` | code-generation u1 | Met |
| NFR6.4 | u2 reliability-requirements | The database refuses a name differing only by capitals | Met on SQLite | `test_rooms_db.py` | code-generation u2 | Met |
| NFR6.5 | u2 reliability-requirements | Room SQL is plain and tested on SQLite; PostgreSQL run carried as open | Met on SQLite | `test_rooms_db.py`; PostgreSQL not run (see limitations) | code-generation u2 | Met |
| NFR4.8 | u2 reliability-requirements | Rooms section shows loading, empty, error; a refused add keeps input | Met in jsdom | `RoomList.test.jsx`, `RoomForm.test.jsx`, `RoomsSection.test.jsx` | code-generation u2 | Met |
| NFR2.5 | u2 security-requirements | Bad name or capacity is 400, never 500 | Met | `test_rooms_api.py` | code-generation u2 | Met |
| NFR2.6 | u2 security-requirements | Bound parameters; SQL text saved as text | Met | `test_rooms_db.py` (quotes and SQL words) | code-generation u2 | Met |
| NFR2.7 | u2 security-requirements | A broken `X-User` is no name, not a 500 | Met | `test_rooms_api.py` | code-generation u2 | Met |
| NFR4.10 | u2 scalability-requirements | 25 rooms returned whole in one answer | Met | `test_rooms_api.py` | code-generation u2 | Met |
| NFR2.8 | u3 security-requirements | Every booking refusal is JSON with `detail` | Met | `test_bookings_api.py` | code-generation u3 | Met |
| NFR2.9 | u3 security-requirements | Bound parameters; quotes give a plain refusal | Met | `test_bookings_api.py`, `test_bookings_db.py` | code-generation u3 | Met |
| NFR2.10 | u3 security-requirements | The 409 holds no person's name | Met | `test_bookings_api.py` | code-generation u3 | Met |
| NFR3.1 | u3 reliability-requirements | Times with Z or an offset are refused | Met | `test_bookings_api.py` | code-generation u3 | Met |
| NFR1.1 | u3 reliability-requirements | The database refuses a second hold on a half-hour | Met on SQLite | `test_bookings_db.py` | code-generation u3 | Met |
| NFR1.2 | u3 reliability-requirements | Two parallel overlapping requests save one | Met | `test_bookings_api.py` (parallel test) | code-generation u3 | Met |
| NFR1.3 | u3 reliability-requirements | A booking and its slots save as one step | Met | `test_bookings_db.py` | code-generation u3 | Met |
| NFR1.4 | u3 reliability-requirements | Slots go with their booking; time can be booked again | Met | `test_bookings_db.py` | code-generation u3 | Met |
| NFR1.5 | u3 performance-requirements | Wait up to 5 seconds, then 503 | Met | `test_bookings_db.py`, `test_bookings_api.py` | code-generation u3 | Met |
| NFR6.6 | u3 reliability-requirements | Booking tables created at start-up with plain SQL, tested on SQLite; PostgreSQL run NOT met | Met on SQLite | `test_bookings_db.py`; PostgreSQL not run (see limitations) | code-generation u3 | Met |
| NFR4.11 | u3 reliability-requirements | Book a room shows its states | Met in jsdom | `BookingForm.test.jsx`, `BookingSection.test.jsx` | code-generation u3 | Met |
| NFR1.6 | u3 scalability-requirements | At most 20 slot rows for one booking | Met | `test_bookings_api.py` (08:00 to 18:00 limit) | code-generation u3 | Met |
| NFR2.11 | u3 observability-requirements | The 503 is logged once with the room id | Met | `test_bookings_api.py::test_a_held_write_answers_503_and_logs_the_room` | code-generation u3 | Met |
| NFR2.12 | u4 security-requirements | List, cancel and remove refusals are JSON | Met | `test_my_bookings_api.py` | code-generation u4 | Met |
| NFR2.13 | u4 security-requirements | Another name is never listed; cancel is 403; owner check first | Met | `test_my_bookings_api.py` | code-generation u4 | Met |
| NFR2.14 | u4 security-requirements | Bound parameters; quotes harm nothing | Met | `test_my_bookings_api.py` | code-generation u4 | Met |
| NFR2.15 | u4 security-requirements | Room list holds only a count | Met | `test_my_bookings_api.py` | code-generation u4 | Met |
| NFR4.12 | u4 reliability-requirements | My bookings and both dialogs show every state | Met in jsdom | `MyBookingsSection.test.jsx`, `ConfirmDialog.test.jsx`, `RoomList.test.jsx` | code-generation u4 | Met |
| NFR6.7 | u4 reliability-requirements | An older database is upgraded in place, twice is harmless | Met on SQLite | `test_my_bookings_db.py` | code-generation u4 | Met |
| NFR1.10 | u4 reliability-requirements | A booking never lands on a removed room | Met | `test_my_bookings_db.py` (room removed inside the write turn) | code-generation u4 | Met |
| NFR1.7 | u4 performance-requirements | Cancel and remove are all-or-nothing | Met | `test_my_bookings_db.py` (failure after the booking delete leaves all unchanged) | code-generation u4 | Met |
| NFR1.8 | u4 performance-requirements | Cancel and remove wait 5 seconds then 503 | Met | `test_my_bookings_db.py`, `test_my_bookings_api.py` | code-generation u4 | Met |
| NFR1.9 | u4 performance-requirements | Cancelling frees the half-hours at once | Met | `test_my_bookings_db.py`, `test_my_bookings_api.py` | code-generation u4 | Met |
| NFR2.16 | u4 observability-requirements | One log line per cancel and removal, ids and time, no names | Met | `test_my_bookings_api.py` | code-generation u4 | Met |

CI obligation: N/A, since neither Testing Contract carries a "run in CI" line and no target depends on one.

## Readiness assessment

- Build-ready: yes.
- Test-ready: yes, on SQLite.
- Deployment-ready: no. Deployment is Operation work, and the API has never run on PostgreSQL.

## Known limitations and outstanding items

- **Not met, found by the cross-unit check:** AC2.2.4 (the database refuses an overlap on SQLite and PostgreSQL) is proven on SQLite only, which also leaves FR2.2 and FR4.5 short. The PostgreSQL test is written and has never run. This is Bolt 3's "proven on both" clause. It is not a matrix row because no NFR or Testing Contract names it.
- The Store has no PostgreSQL runtime support at all (connection, parameter style, schema, and u4's upgrade is SQLite only). No Unit owns it.
- Page behaviour was checked in jsdom only, never in a real browser, and no live check through the Vite proxy was made.
- Python 3.14 and Node 22 are used, not the documents' 3.12 and 24.
- A Starlette `httpx2` warning and 6 npm audit findings in development tools are left alone.

## Sources

- `code-generation-plan.md`, `unit-test-instructions.md` and `code-summary.md` of each Unit (code-generation)
- every `nfr-requirements` and `nfr-design` file of each Unit
- `test-results.md`, `build-instructions.md` and `cross-unit-traceability.md` of this stage

## Assumptions & Open Questions

- [assumption] NFR6.5 and NFR6.6 are Met as written, because their text asks for a SQLite test and records the PostgreSQL run as an open item rather than as the target.
- [open] An owner for the PostgreSQL proof and for Store's PostgreSQL support: CI Pipeline or Operation with a PostgreSQL service, or an accepted gap.
