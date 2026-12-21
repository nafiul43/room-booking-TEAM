# Rules: u4-my-bookings

```yaml
rules:
  - id: BR4.1
    statement: Listing and cancelling bookings need a name in the X-User header.
    category: validation
    applies_to: GET /api/v1/bookings, DELETE /api/v1/bookings/{id}
    trigger: a request with no usable X-User name
    logic: IF the X-User header is missing, blank, or cannot be decoded THEN refuse with 400 "Enter your name first." and change nothing. The page also stops before sending (BR2.7).
    violation: 400 {"detail": "Enter your name first."}
    source: AC3.1.1, AC3.2.2
  - id: BR4.2
    statement: My bookings lists the caller's bookings that have not ended, soonest first.
    category: policy
    applies_to: GET /api/v1/bookings
    trigger: the page asks for my bookings
    logic: Answer 200 with every booking whose user name matches the caller (BR4.3) and whose end is later than the current office time (the server's local time, to the minute), ordered by start then id. Each item has id, room_id, room_name, user_name, start, end. IF there are none THEN answer 200 with an empty list, which is not an error. Bookings that have ended are not listed (the person's choice Q2 = A).
    violation: not applicable; no booking of another person is ever returned
    source: AC3.1.1, AC3.1.2, Q2
  - id: BR4.3
    statement: Two names are the same person when they match ignoring capitals A to Z and spaces at the edges.
    category: policy
    applies_to: GET /api/v1/bookings, DELETE /api/v1/bookings/{id}
    trigger: a name is compared with the name on a booking
    logic: The caller's name and the booking's name are both trimmed and folded the same way room names are (the A to Z letters to lower case, nothing else), by the same SQL expression Store already uses for rooms. The booking keeps the name as it was typed when it was made; only the comparison ignores capitals. The caller's name is trimmed of all edge white space by the Api before the comparison, and the name stored on a booking was trimmed the same way when it was made, so the SQL only needs to fold letters.
    violation: not applicable
    source: AC3.1.1, AC3.2.2, Q3
  - id: BR4.4
    statement: Only the owner cancels a booking, and only until it ends.
    category: authorization
    applies_to: DELETE /api/v1/bookings/{id}
    trigger: a request to cancel a booking
    logic: IF the id is not a whole number or no booking has it THEN refuse with 404 "Booking not found."; ELSE IF the booking's name does not match the caller (BR4.3) THEN refuse with 403 "You can only cancel your own bookings." and keep the booking; ELSE IF its end is not later than the current office time THEN refuse with 404 "That booking has already ended." and keep it; ELSE cancel it (BR4.5). A booking that has started but not ended can be cancelled. The owner check comes before the ended check, so a stranger learns nothing about an ended booking.
    violation: 400, 403 or 404 with detail, nothing changed
    source: AC3.2.2, AC3.2.3
  - id: BR4.5
    statement: Cancelling deletes the booking and frees its half-hours in the same step.
    category: constraint
    applies_to: Booking, BookingSlot, Store
    trigger: a booking passes BR4.4
    logic: Store deletes the booking row under the same write turn and the same 5 second wait as booking (a held turn answers 503 "The system is busy. Please try again."); the slot rows go with it by the cascade from u3-booking (BR3.12), so the half-hours can be booked again at once. Answer 204 with no body. A test cancels a booking and books the same half-hours again.
    violation: not applicable
    source: AC3.2.1
  - id: BR4.6
    statement: Removing a room cancels its bookings that have not ended and keeps the rest as history, in one step.
    category: constraint
    applies_to: Room, Booking, Store
    trigger: DELETE /api/v1/rooms/{id}
    logic: IF the id is not a whole number, or no room has it, or the room is already removed THEN refuse with 404 "Room not found." and change nothing. ELSE, in one step, delete every booking of the room whose end is later than the current office time (a booking in progress counts; its slots go by the cascade) and mark the room removed with the current office time. Bookings that have ended stay, still pointing at the room. Answer 204. If the step cannot be saved because another booking holds the write turn for more than the wait, the same busy answer as booking is given (503 "The system is busy. Please try again.") and nothing changes.
    violation: 404 or 503 with detail
    source: AC1.3.1, AC1.3.3, FR1.3, Q1
  - id: BR4.7
    statement: A removed room is gone from the page and from booking, and its name can be used again.
    category: constraint
    applies_to: Room, GET /api/v1/rooms, POST /api/v1/rooms, POST /api/v1/bookings
    trigger: a room is marked removed
    logic: The room list leaves out removed rooms, and so do the room lookup and the taken-name check (a removed room's name is not taken). Booking a removed room is answered like a room that does not exist (404 "Room not found."). Because a booking and a removal can arrive at the same moment, creating a booking re-reads the room inside its write turn and refuses with the same 404 when the room is missing or removed, so a booking can never land on a room removed a moment before. The unique room name rule applies only among rooms whose removed_at is empty (NULL), so a new room may take a removed room's name (the person's earlier choice for rooms). The room's row stays so old bookings keep its name.
    violation: 404 for booking a removed room; no new refusal for the name
    source: AC1.3.1, Q1
  - id: BR4.8
    statement: Each room in the list carries how many of its bookings removing it would cancel.
    category: calculation
    applies_to: GET /api/v1/rooms, Room
    trigger: the room list is read
    logic: upcoming_bookings is the number of bookings of that room, from all people together, whose end is later than the current office time. It is exactly the set BR4.6 would cancel. (contract-summary.md words it as bookings that start in the future; it is brought in line with FR1.3 when this Unit's code is built.) Only the count is sent, never names or times.
    violation: not applicable
    source: AC1.3.2, FR1.3
  - id: BR4.9
    statement: The My bookings section tells the person what is going on in every state.
    category: policy
    applies_to: My bookings section
    trigger: the page loads, the name changes, or a booking is made, cancelled or a room removed
    logic: With no name entered it says "Enter your name to see your bookings." and asks for nothing. While loading it says so. With a name and no bookings it says "You have no upcoming bookings." (not an error). Otherwise it lists room, start and end with a Cancel button on each row. A refused request shows the detail message of the answer; an unreachable API shows "API not reachable". The list is read again after any booking, cancel or room removal, and when the name changes.
    violation: not applicable
    source: AC3.1.2, AC3.1.1
  - id: BR4.10
    statement: Cancel and Remove ask for confirmation first.
    category: policy
    applies_to: ConfirmDialog, Cancel button, Remove button
    trigger: the person presses Cancel on a booking or Remove on a room
    logic: A dialog opens. Cancel says "Cancel your booking of <room> on <day>, <start> to <end>?"; Remove says "Remove <room>? <n> upcoming bookings will be cancelled. Past bookings are kept as history." using the room's upcoming_bookings (with one booking, "1 upcoming booking will be cancelled."; with none, the sentence about cancelling is left out). The dialog has a confirm button and a Keep button; nothing is sent until confirm. Focus moves into the dialog and back to the button it came from, and Escape closes it. A refusal from the answer is shown with its detail inside the section the button belongs to.
    violation: not applicable
    source: AC1.3.2
  - id: BR4.11
    statement: A database made by an earlier version is upgraded in place when the API starts.
    category: constraint
    applies_to: Store
    trigger: the API starts
    logic: IF the room table has no removed-at column THEN add it, empty for every existing room, and replace the room name unique index with one that covers only rooms not removed. Safe to repeat; no existing room or booking changes.
    violation: not applicable
    source: Q1
```

## Summary

| Rule | Plain meaning |
|---|---|
| BR4.1 | A name is required to list or cancel |
| BR4.2 | My bookings: yours only, not ended, soonest first, empty is fine |
| BR4.3 | Names match ignoring capitals and edge spaces |
| BR4.4 | Owner only, until it ends: 404 / 403 / 404 |
| BR4.5 | Cancel deletes the booking and frees the half-hours |
| BR4.6 | Remove room: cancel what has not ended, keep history, one step |
| BR4.7 | Removed rooms vanish; the name is free again |
| BR4.8 | Room list carries the count removing would cancel |
| BR4.9 | My bookings states and messages |
| BR4.10 | Confirmation dialogs |
| BR4.11 | Upgrade an older database when the API starts |

## Sources

- stories.md (user-stories): US1.3, US3.1, US3.2 and their criteria
- requirements.md (requirements-analysis): FR1.3, FR3.1, FR3.2, FR3.3
- contract-summary.md (contract-design): the U4 routes and the room count
- rules.md and entities.md of u2-rooms and u3-booking: the name fold, the cascade
- [Q1], [Q2] and [Q3] answers in functional-design-questions.md

## Assumptions & Open Questions

- [assumption] "Not yet ended" decides both the cancel check and the count, as FR1.3 says; the contract's "start in the future" wording is corrected in Code Generation.
- [assumption] The two dialog sentences in BR4.10 are the Unit's wording; the refined mockup text for the Cancel dialog was an open item (R-06) and is settled here.
- [accepted] The count shown in the remove dialog is read when the room list was last loaded, so it can be a little stale by the time the person confirms; removal cancels whatever has not ended at that moment.
- [open] u3-booking's room lookup must treat a removed room as not found (BR4.7); that is a small change to its code, made in this Unit's Code Generation.
- [open] The upgrade in BR4.11 is SQLite only, like the rest of Store; PostgreSQL support still has no owning Unit.
