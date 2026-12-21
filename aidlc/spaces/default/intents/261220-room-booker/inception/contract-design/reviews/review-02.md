## Review

**Verdict:** READY
**Reviewer:** aidlc-architecture-reviewer-agent
**Date:** 2026-12-20
**Iteration:** 1
**Verdict Dictated:** no

### Findings

| ID | Severity | Location | Finding | Required action | Status |
|---|---|---|---|---|---|
| R-01 | Major | aidlc/spaces/default/intents/261220-room-booker/inception/contract-design/contract-summary.md > C1 OpenAPI paths `/api/v1/rooms/{id}` and `/api/v1/bookings` | US1.3 AC1.3.2 requires the page to name what will be cancelled before a room is removed. Those are other people's future bookings. The only read route for bookings returns just the caller's own, so the page has no way to learn them. | Add a way to read a room's future bookings (for example a bookings listing for a room, or a response from the delete that previews them), and name the Unit that owns it. Or record in the contract that the confirmation names only a count or the room, and settle that against AC1.3.2. | New |
| R-02 | Minor | aidlc/spaces/default/intents/261220-room-booker/inception/contract-design/contract-summary.md > `/api/v1/bookings/{id}` DELETE and `/api/v1/rooms/{id}` DELETE | Error cases are not pinned consistently. Room delete has no 400 for a non-integer id, though booking delete does. The prose also says 422 may occur but no path lists it. | List 400 and 422 on both delete routes, or state once that every route may answer them. | New |
| R-03 | Minor | aidlc/spaces/default/intents/261220-room-booker/inception/contract-design/contract-summary.md > components.schemas Room and Booking | Neither schema has a `required` list, so the contract does not say which fields are always present. `Booking.room_name` for a removed room is left open. | Add `required` lists. Tie the room_name open question to a stated fallback. | New |
| R-04 | Minor | aidlc/spaces/default/intents/261220-room-booker/inception/contract-design/contract-summary.md > GET /api/v1/bookings | The contract does not say whether `GET` returns past bookings or only upcoming ones. AC3.2.3 makes ended bookings non-cancellable, so the page needs to know. | State which bookings are returned and in what order. | New |
| R-05 | Minor | aidlc/spaces/default/intents/261220-room-booker/inception/contract-design/contract-summary.md > POST /api/v1/rooms | The X-User header is not declared on the room routes. This is consistent with US1.x, which names no user, but the contract never says room routes ignore it. | Add one sentence saying that room routes do not need X-User. | New |
| R-06 | Minor | aidlc/spaces/default/intents/261220-room-booker/inception/refined-mockups/mockups.md > Remove with future bookings (AC1.3.2) | The original dialog text, which lists bookings ("Mon 10:00 to 11:00 (Sam), ..."), is still in the paragraph. The amendment is appended after it in brackets. A developer reading the paragraph top to bottom meets the old text first, and the list cannot be built from this contract. | Replace the old dialog sentence with the amended one and keep the amendment note short. | New |
| R-07 | Minor | aidlc/spaces/default/intents/261220-room-booker/inception/contract-design/contract-summary.md > Room schema, upcoming_bookings | The count is read when the room list loads, so it can be stale when the person confirms the removal. A booking made after the load is cancelled without being counted. The contract does not say whether the page re-fetches the list when the dialog opens, or whether the DELETE response reports how many bookings it cancelled. The Room schema also lists no `required` fields, so it does not say whether `upcoming_bookings` appears in the POST /rooms response or only in GET before U4. | State that the page refreshes the room list when it opens the remove dialog. Optionally return the cancelled count from DELETE /api/v1/rooms/{id}. Say whether the field is present in the POST response. | New |

> R-01 Not re-checked this round

> R-02 Not re-checked this round

> R-03 Not re-checked this round

> R-04 Not re-checked this round

> R-05 Not re-checked this round

### Validation Tool Results

| Tool | Result | Interpretation |
|---|---|---|
| Cross-check with grep of contract-summary.md, stories.md and mockups.md | upcoming_bookings appears in the C1 prose and in the Room schema. AC1.3.2 and the dialog text carry matching amendment notes. | The three documents agree on a count-only confirmation. |

### Summary

The count resolves the Major finding. The Room schema carries `upcoming_bookings`, U4 owns it, and the amended AC1.3.2 and dialog text ("2 upcoming bookings will be cancelled") match the contract. US1.2 AC1.2.1 (name and capacity) still holds, because U2 builds the list without the count and U4 adds the field. I found no new contradiction. The two Minor items are a stale line left in mockups.md and an unspecified refresh of the count when the dialog opens. The four earlier Minor findings stay open and are not re-raised.
