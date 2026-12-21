## Review

**Verdict:** READY
**Reviewer:** aidlc-architecture-reviewer-agent
**Date:** 2026-12-21
**Iteration:** 1
**Verdict Dictated:** no

### Findings

| ID | Severity | Location | Finding | Required action | Status |
|---|---|---|---|---|---|
| R-01 | Minor | aidlc/spaces/default/intents/261220-room-booker/construction/u4-my-bookings/nfr-design/reliability-design.md > NFR6.7 | The design says to "read the room name index from sqlite_master" and act when it is "the old kind", but never says how old and new are told apart. The old and new index share the name `room_name_folded` in `db.py`, so a developer must guess the test (for example, the stored SQL has no `removed_at IS NULL` part). | State the test, for example "the index named room_name_folded exists and its SQL does not contain `removed_at`", and that a missing index is simply created. | New |
| R-02 | Minor | aidlc/spaces/default/intents/261220-room-booker/construction/u4-my-bookings/nfr-design/reliability-design.md > NFR6.7 | The order of start-up steps is not fixed. `init_db()` today runs `CREATE UNIQUE INDEX IF NOT EXISTS room_name_folded`, and a fresh database also needs the new partial index and the `removed_at` column from the start. If the new `init_db` creates the partial index before the upgrade adds the column on an older database, the order matters. Q1 = A covers only the swap itself. | Say that fresh databases are created with the column and the partial index, and that the upgrade runs after table creation and before the API serves requests. | New |
| R-03 | Minor | aidlc/spaces/default/intents/261220-room-booker/construction/u4-my-bookings/nfr-design/reliability-design.md > NFR6.7 | The upgrade takes a write turn at start. What happens when that turn stays busy past the wait (another process holds it) is not designed: start-up fails, or retries. | Add one sentence: the start fails loudly with the busy error and the old index stays (the all-or-nothing swap already guarantees that). | New |
| R-04 | Minor | aidlc/spaces/default/intents/261220-room-booker/construction/u4-my-bookings/nfr-design/performance-design.md > NFR1.7 | Cancel is described as "one statement", but BR4.4 requires the existence, owner and ended checks first. The design does not say these checks run inside the write turn after `BEGIN IMMEDIATE`. Without that, a booking could be removed by a room removal between check and delete (the delete would then hit zero rows). | State that the checks and the delete share the write turn, and that zero rows deleted answers 404 "Booking not found." | New |

### Validation Tool Results

| Tool | Result | Interpretation |
|---|---|---|
| Traceability read of `nfr-design/traceability.json` against `nfr-requirements/traceability.json` and the requirement files | All of NFR1.7 to NFR1.10, NFR2.12 to NFR2.16, NFR4.12 and NFR6.7 are designed and mapped. NFR1.5 is listed as upstream (from u3-booking) and points at NFR1.8, which is correct. NFR3 and NFR5 are N/A upstream and not repeated | Complete and traceable. No tool was run; this was a manual cross-check |
| Spot-check of `backend/roombooker/db.py` | The index is named `room_name_folded` and created with `IF NOT EXISTS`. `foreign_keys = ON` is set in `connect()`. The booking connection uses `isolation_level=None` | The swap by name is feasible. Dropping it is legal because it is a plain index, not an automatic one from a UNIQUE column. The cascade assumption holds |

### Summary

The design is implementable. Every NFR id is covered and it follows the u3-booking write-turn pattern (`BEGIN IMMEDIATE`, 5 second wait, 503). The re-read of the room inside the write turn, together with removal taking the same turn, closes the booking-versus-removal race. The Q1 = A swap (check, then drop and create in one turn) is safe to repeat and rolls back to the old index on a crash. Only four Minor gaps remain, about how the old index is recognised, step order, a busy start-up and the checks inside the cancel turn.
