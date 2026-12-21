## Review

**Verdict:** READY
**Reviewer:** aidlc-architecture-reviewer-agent
**Date:** 2026-12-21
**Iteration:** 1
**Verdict Dictated:** no

### Findings

| ID | Severity | Location | Finding | Required action | Status |
|---|---|---|---|---|---|
| R-01 | Minor | backend/roombooker/api.py > line 174 comment on `db.start_store()` | The comment says start-up "creates the room and booking tables and indexes only when missing", but `start_store()` also runs `upgrade_room_table()`, which adds a column and swaps the room name index. | Reword the comment to mention the in-place upgrade (BR4.11). | New |
| R-02 | Minor | backend/roombooker/db.py > `_in_use()` | Every `get_room`, `list_rooms`, `room_name_taken` and booking re-read runs an extra `PRAGMA table_info(room)`. It exists only so early room-only tests work on a not-yet-upgraded table. The summary records this as a deviation. | Acceptable for the stated load. Optionally drop it once the early tests call `start_store()`. | New |
| R-03 | Minor | aidlc/spaces/default/intents/261220-room-booker/construction/u4-my-bookings/code-generation/code-summary.md > Written but not run | PostgreSQL has never run, and Bolt 3's "proven on both engines" is still unmet. The summary says so plainly, but the upgrade SQL (`sqlite_master`, `PRAGMA`, `ALTER TABLE`) is SQLite-only and no Unit owns the port. | Keep the open question visible at the gate. Decide an owner (Build and Test or Operation CI with a PostgreSQL service) or record it as an accepted gap. | New |
| R-04 | Minor | backend/roombooker/api.py > `DELETE /api/v1/rooms/{room_id}` | Room removal needs no `X-User` name, which matches BR4.6 (BR4.1 covers only listing and cancelling). Anyone can remove a room, and the log line carries no name. | None. Noted so the person sees the choice at the gate. | New |

### Validation Tool Results

| Tool | Result | Interpretation |
|---|---|---|
| `make verify` (run by me) | ruff clean; 69 backend passed, 1 skipped; 44 frontend passed; build done | Matches the summary's counts. The one skip is the PostgreSQL case. |

**Checks against the brief**

- **Owner then ended order:** `cancel_booking` reads the row and compares the folded name in one query inside the write turn. It raises not found, then not yours (403), then ended (404). Ids that are not whole numbers get 404 from `whole_number`. Matches BR4.4.
- **Cancel and removal in one write turn:** both use `_write_turn()` (`BEGIN IMMEDIATE`, rollback on any error, 5 second wait). A held turn gives StoreBusy and then 503 with the fixed busy sentence. Removal deletes the unended bookings and sets `removed_at` in the same turn. Slot rows go by the cascade, and `foreign_keys` is ON in `connect()`.
- **Booking re-reads the room:** `create_booking` selects the room inside its write turn and raises RoomNotFound, which becomes 404. This covers BR4.7 and NFR1.10.
- **Start-up index swap:** the whole upgrade runs in one transaction. SQLite DDL is transactional, so a failure keeps the old index. Repeat runs are no-ops because the check looks for `removed_at` in the stored index SQL. On an already-upgraded database, `init_db`'s `CREATE UNIQUE INDEX IF NOT EXISTS` is a no-op because the name exists. A busy start-up raises loudly, as the summary says.
- **Bound parameters:** all values are `?` parameters. Only fixed fragments are interpolated: `_fold`, `_in_use` and the placeholder marks.
- **No names in logs:** the cancel, removal and busy log lines carry ids and times only.
- **Error shapes:** all errors are `{"detail": ...}` with the 400, 403, 404 and 503 codes from BR4.1, BR4.4 and BR4.6.
- **Rules covered:** BR4.1 to BR4.8 and BR4.11 are in code and have backend tests. BR4.9 and BR4.10 are in the frontend components (`MyBookingsSection`, `ConfirmDialog`, `RoomList`) with tests.
- **Summary honesty:** deviations are listed, including the assertion-protection workaround, the heredoc write and the PostgreSQL gap.

### Summary

The implementation matches the rules: check order, one write turn per cancel or removal, the booking re-read, a safe repeatable index swap, bound parameters and no names in logs. Verification is green. Only Minor items remain: a stale comment, a PRAGMA shortcut, and the unresolved PostgreSQL proof that the summary already discloses.
