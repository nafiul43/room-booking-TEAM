## Review

**Verdict:** READY
**Reviewer:** aidlc-architecture-reviewer-agent
**Date:** 2026-12-20
**Iteration:** 1
**Verdict Dictated:** no

### Findings

| ID | Severity | Location | Finding | Required action | Status |
|---|---|---|---|---|---|
| R-01 | Major | aidlc/spaces/default/intents/261220-room-booker/construction/u2-rooms/functional-design/rules.md > BR2.3 and entities.md > Room.name | BR2.3 says "the Store's unique rule" enforces unique names among rooms that exist now (Q3 = A), but never says what the rule is made of. This Unit creates the Room table, so the rule is fixed here. If U4 removes a room by marking it instead of deleting the row, a plain unique rule on the lower-cased name would block reusing the name, and nothing in U1 or U2 provides a way to change a table after it exists. Case-insensitive uniqueness is also not one feature on both databases: SQLite and PostgreSQL both need an index on the lower-cased name, and a "live rooms only" rule needs a partial index on both. | State in BR2.3 or entities.md the exact guarantee the database gives: unique on the lower-cased trimmed name, over live rooms only, and written so it works the same on SQLite and PostgreSQL. Say whether U4 must delete the row (so a plain index is enough) or mark it (so a partial index is needed now). Add one test requirement: an insert that differs only by capitals is rejected by the database, not only by the API check. | New |
| R-02 | Minor | aidlc/spaces/default/intents/261220-room-booker/construction/u2-rooms/functional-design/rules.md > BR2.8 and functional-spec.md > Workflow: add a room step 5 | The page must "move focus to the field it names", but the only signal is the free-text `detail` (400 for name, 400 for capacity, 409 for name). A developer has to guess between parsing the message and mapping by status. | Say how the page picks the field, for example: 409 and the "Room name is required." message go to the name field, and the capacity message goes to the capacity field. Or add a fixed rule that the page checks the same two conditions before sending. | New |
| R-03 | Minor | aidlc/spaces/default/intents/261220-room-booker/construction/u2-rooms/functional-design/rules.md > BR2.6 | The entered name is sent as an HTTP header. A browser refuses header values with characters outside Latin-1, so a name such as one written in Chinese or Arabic would make every request fail. The rule says nothing about this. | Decide and write down the behaviour: for example encode the value in the header and decode it in the API, or refuse such names in the field with a clear message. Note it as an open question for U3/U4 if the API side is theirs. | New |
| R-04 | Minor | aidlc/spaces/default/intents/261220-room-booker/construction/u2-rooms/functional-design/rules.md > BR2.2 | "Whole number" is undefined for the edge inputs the API will really get: `8.0`, `"8"`, `true`, a very large number, and a missing field. | List the accepted and refused forms in one line (for example, only a JSON integer from 1 up to a stated maximum), so tests can pin them. | New |
| R-05 | Minor | aidlc/spaces/default/intents/261220-room-booker/construction/u2-rooms/functional-design/rules.md > BR2.7 and traceability.json > AC4.1.2 | AC4.1.2 is marked OK against BR2.7, but its pass/fail outcome (book or cancel with no name sends nothing) can only be observed once U3 and U4 exist. This Unit defines "a check that U3 and U4 call" without saying what it takes and returns. The split itself (field and check here, applied in U3/U4) is sound. | Name the check's behaviour in one line: it returns whether a trimmed name is present, and when not, shows the field error and moves focus. Add a note in traceability.json that the end-to-end outcome is verified in U3 and U4, so those Units cannot skip it. | New |
| R-06 | Minor | aidlc/spaces/default/intents/261220-room-booker/construction/u2-rooms/functional-design/rules.md > BR2.3 and BR2.5 | "Ignoring capitals" is not the same on both databases for non-English letters: SQLite lower-cases only plain ASCII letters by default, PostgreSQL follows the database locale. A name such as "Zoë" could be unique on one and not the other, and the list order could differ. | State the scope of "ignoring capitals" (for example, plain letters A-Z only, or fold in Python before saving) so both databases agree. | New |

### Validation Tool Results

| Tool | Result | Interpretation |
|---|---|---|
| validate-functional-design (none named for this stage in the brief) | Not run | No tool was listed; checks done by reading. All seven acceptance criteria of US1.1, US1.2 and US4.1 map to a rule in traceability.json, and every mapped rule ID exists in rules.md. |

### Summary

The design is complete and consistent: every criterion of US1.1, US1.2 and US4.1 has a rule with a pass/fail outcome, the 400/409/201 shapes and `/api/v1/rooms` match the contract, the Room entity holds only id, name and capacity, both assumptions are labelled, and no code is present. The one real gap is that the database-side unique rule is not pinned down for SQLite and PostgreSQL, nor tied to how U4 will remove a room; fixing that now avoids a table change later. The rest are small clarifications.
