## Review

**Verdict:** READY
**Reviewer:** aidlc-architecture-reviewer-agent
**Date:** 2026-12-20
**Iteration:** 1
**Verdict Dictated:** no

### Findings

| ID | Severity | Location | Finding | Required action | Status |
|---|---|---|---|---|---|
| R-01 | Major | aidlc/spaces/default/intents/261220-room-booker/construction/u2-rooms/nfr-design/reliability-design.md > NFR6.5 | The table SQL is called portable ("an integer key"), but the way a self-numbering key is declared and the way the new id is read back differ between SQLite and PostgreSQL. The design does not say which form `roombooker/db.py` uses or how one statement set serves both. A developer must guess, and the PostgreSQL check is not planned. | State the pattern: either one key declaration both engines accept, or a small per-engine branch inside `db.py` chosen by `DATABASE_URL`. Say how the new id is returned. Say how a duplicate-name error from each driver is mapped to the one Store duplicate error. | New |
| R-02 | Major | aidlc/spaces/default/intents/261220-room-booker/construction/u2-rooms/nfr-design/reliability-design.md > NFR6.4 (index on `lower(name)`) | `lower()` does not fold the same way on both engines. SQLite folds only A to Z. PostgreSQL's `lower()` also folds other letters under a UTF-8 locale. So "Éa" and "éa" are different on SQLite and equal on PostgreSQL. This contradicts BR2.3's scope note, which says other letters are compared as typed. The same gap affects the API's look-first check and the "name order ignoring capitals" ordering (BR2.5), neither of which the design pins to an expression. | Pick one rule and write it down. Either accept that PostgreSQL also folds other letters and amend the BR2.3 scope note, or constrain the folding to A to Z on both engines. State that the look-first check and the list ordering use the same expression as the index. Record the divergence in the existing PostgreSQL open item. | New |
| R-03 | Minor | aidlc/spaces/default/intents/261220-room-booker/construction/u2-rooms/nfr-design/security-design.md > NFR2.6 | The design names `?` placeholders "on SQLite". PostgreSQL drivers use a different placeholder style, and the design does not say how `db.py` copes. | Add one sentence on how placeholders are chosen per `DATABASE_URL`. This can be folded into the portability fix above. | New |
| R-04 | Minor | aidlc/spaces/default/intents/261220-room-booker/construction/u2-rooms/nfr-design/security-design.md > NFR2.5 | The capacity upper bound 2147483647 is consistent with NFR2.5 and BR2.2. But BR2.2 gives only one detail sentence, "Capacity must be a whole number of at least 1.". That sentence is misleading for a value above the bound. | State which detail text an over-bound capacity gets. | New |
| R-05 | Minor | aidlc/spaces/default/intents/261220-room-booker/construction/u2-rooms/nfr-design/reliability-design.md > Assumptions & Open Questions | The section says "None". The requirements carry an open item that the Room table and index get no PostgreSQL run. The design mentions it in prose only. The design's traceability.json also leaves NFR6.3, which it cites, out of upstream_ids. | Carry the open item into this section. Add NFR6.3 to traceability.json. | New |
| R-06 | Minor | aidlc/spaces/default/intents/261220-room-booker/construction/u2-rooms/nfr-design/reliability-design.md > Table creation | Create-if-missing at start is safe for the single process. A second API process starting at once on PostgreSQL could race on the create. | Add a line saying one process is assumed, or that a failed create on start is retried or tolerated. | New |

### Validation Tool Results

| Tool | Result | Interpretation |
|---|---|---|
| None run | The stage lists no validation tool in the brief. I cross-checked by reading. | Every NFR in the check list (NFR2.5, 2.6, 2.7, 4.4, 4.8, 4.10, 6.4, 6.5) has a design in a named file, and traceability.json lists all eight. No file contains implementation code. The 2147483647 bound and the integer check match across the requirements, the design and BR2.2. No unrequested pattern was added: the only extra row is table creation, which Q1 and NFR6.3 ask for. Nothing contradicts plain SQL, the constraint in the database, `db.py` only, or no ORM. |

### Summary

The design is complete, at pattern level, and consistent with the requirements, the functional design and the team rules. Two Majors remain, both about PostgreSQL behaviour: the portable key declaration and the different `lower()` folding. They stay within the READY limit, but they should be fixed before the deploy. Fixing them now is cheaper, because the PostgreSQL run for rooms is not planned.
