## Review

**Verdict:** NOT-READY
**Reviewer:** aidlc-architecture-reviewer-agent
**Date:** 2026-12-20
**Iteration:** 1
**Verdict Dictated:** no

### Findings

| ID | Severity | Location | Finding | Required action | Status |
|---|---|---|---|---|---|
| R-01 | Major | aidlc/spaces/default/intents/261220-room-booker/construction/u3-booking/nfr-design/reliability-design.md > NFR1.4 | The design makes `booking_slot.room_id` reference `room(id)` with no ON DELETE action and turns SQLite foreign keys on for every connection. `booking.room_id` is also a reference to Room (entities.md) with no stated action. contract-summary.md says removing a room cancels future bookings but keeps past ones as history. With foreign keys on, a room that still has past booking rows, and their slot rows, cannot be deleted, so room removal in u4 would fail or leave orphans. The design does not choose between a cascade, a soft delete, or leaving the references off. | State the ON DELETE behaviour for `booking.room_id` and `booking_slot.room_id`. It must agree with "past bookings are kept" (for example, mark a room removed instead of deleting it, or drop the room reference on past slots). Also say how u4's room removal works with foreign keys on, and add a test for it. | New |
| R-02 | Major | aidlc/spaces/default/intents/261220-room-booker/construction/u3-booking/nfr-design/reliability-design.md > NFR1.5 | The write-turn design cannot be built as written. Python's `sqlite3` opens transactions by itself in its default mode, and an explicit `BEGIN IMMEDIATE` conflicts with that. Nothing says how Store configures the connection (autocommit or manual transaction control). Nothing says where the 5 second "setting the test can shorten" lives (the `connect` timeout, `busy_timeout`, or an environment variable). Nothing says how Store tells "database is locked" from other `OperationalError`s when it raises the busy error. The 5 second blocking wait also assumes the route runs in a worker thread. If the route is `async def` with the blocking `sqlite3` call, the wait freezes the whole server, and the parallel-thread test in NFR1.2 would not exercise real concurrency. | Specify the connection mode that lets `BEGIN IMMEDIATE` and rollback work. Name the wait setting and where it is read. Define the exact error that becomes the busy error. State that the booking route is a plain `def` (threadpool), or that the call runs off the event loop. | New |
| R-03 | Major | aidlc/spaces/default/intents/261220-room-booker/construction/u3-booking/nfr-design/traceability.json | `NFR2.11` is a requirement (observability-requirements.md). It is designed in observability-design.md and listed in logical-components.md. It is missing from both `upstream_ids` and `coverage`, so the design's own coverage record claims 12 items when 13 exist. | Add NFR2.11 to `upstream_ids` and `coverage`, pointing to `observability-design.md NFR2.11`. | New |
| R-04 | Minor | aidlc/spaces/default/intents/261220-room-booker/construction/u3-booking/nfr-design/reliability-design.md > NFR1.3 and NFR1.5 | The design does not say whether the clash read for the 409 message runs inside or after the rolled-back transaction on SQLite, and does not say whether it holds the write turn. The text gives "before the clash is read" only for PostgreSQL. The order differs between engines and is left to the developer. | Give one explicit order for both engines: refusal, rollback, then the clash read on a fresh read. | New |
| R-05 | Minor | aidlc/spaces/default/intents/261220-room-booker/construction/u3-booking/nfr-design/reliability-design.md > NFR1.5 | The journal mode is not set. In SQLite's default rollback-journal mode, an open read from `GET` routes can block the write turn for the whole 5 seconds, so a read can cause a false "busy". The security of the wait promise depends on this. | State the journal mode (for example WAL) or record that reads are short enough that it does not matter. | New |
| R-06 | Minor | aidlc/spaces/default/intents/261220-room-booker/construction/u3-booking/nfr-design/reliability-design.md > Assumptions & Open Questions | Open items stay open: the PostgreSQL overlap proof has no place where it runs, and Store has no PostgreSQL support in any Unit. The contract-summary.md update that adds 503 is deferred to Code Generation, and contract-summary.md does not list 503 yet. NFR6.6 is therefore only an SQLite design. | Keep the items visible at the gate. Make sure the person decides on the PostgreSQL proof, and that the 503 contract update becomes an explicit Code Generation task. | New |

### Validation Tool Results

| Tool | Result | Interpretation |
|---|---|---|
| Manual cross-reference of NFR IDs (nfr-requirements vs nfr-design files) | NFR1.1 to NFR1.6, NFR2.8 to NFR2.10, NFR3.1, NFR4.11 and NFR6.6 resolve; NFR2.11 is designed but missing from traceability.json | Matches the traceability finding |
| Check of contract-summary.md for 503 | Not listed | Recorded as an open item; Code Generation must add it |

### Summary

The reliability and security designs mostly map to their requirements, but two gaps would force the developer to guess. The room foreign keys conflict with "past bookings are kept" when a room is removed. The SQLite `BEGIN IMMEDIATE` and 5 second wait lack the connection mode, the wait setting and the thread model. The traceability file also omits NFR2.11.
