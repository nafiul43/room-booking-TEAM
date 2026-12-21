# Functional Spec: u4-my-bookings

See and cancel your own bookings, and remove a room. Implements US1.3, US3.1 and US3.2 (stories.md).

## Workflows

### W1 My bookings (US3.1)

1. The page asks `GET /api/v1/bookings` with the name in `X-User`, when a name is entered, when the page loads, when the name changes, and after any booking, cancel or room removal.
2. Api checks the name (BR4.1) and asks Store for the caller's bookings that have not ended (BR4.2, BR4.3).
3. The page shows the states of BR4.9: no name, loading, empty (not an error), list, or the refusal's message.

### W2 Cancel a booking (US3.2)

1. The person presses Cancel on a row; the confirmation dialog opens (BR4.10).
2. On confirm the page sends `DELETE /api/v1/bookings/{id}` with `X-User`.
3. Api runs BR4.4 in order: name, exists, owner, not ended. Store deletes the booking; its half-hours are free at once (BR4.5). Answer 204.
4. The page closes the dialog and reads the list again. A refusal shows its message and keeps the booking.

### W3 Remove a room (US1.3)

1. The room list shows `upcoming_bookings` for every room (BR4.8). The person presses Remove; the dialog states the count (BR4.10).
2. On confirm the page sends `DELETE /api/v1/rooms/{id}`.
3. Api asks Store, in one step, to delete the room's bookings that have not ended and mark the room removed (BR4.6). Answer 204; a missing or already removed room is 404; a held write turn is 503.
4. The page reads the room list and My bookings again; the room is gone from both and from the booking form.

## State of a room

```mermaid
stateDiagram-v2
  [*] --> InUse: created
  InUse --> Removed: remove (cancels bookings not ended)
  Removed --> [*]
```

Text fallback: a room is in use until it is removed; removal is final and its name becomes free.

## State of a booking

```mermaid
stateDiagram-v2
  [*] --> Upcoming: booked
  Upcoming --> Gone: cancelled by owner, or room removed
  Upcoming --> History: end time passes
```

Text fallback: a booking is upcoming (or in progress) until its end passes, when it becomes history, or until it is cancelled or its room is removed, when it is deleted.

## Rules summary (derived from rules.md)

BR4.1 name needed; BR4.2 yours only, not ended; BR4.3 names ignore capitals; BR4.4 owner only until it ends; BR4.5 cancel frees the half-hours; BR4.6 remove cancels what has not ended, in one step; BR4.7 removed rooms vanish and the name is free; BR4.8 count on each room; BR4.9 and BR4.10 states and dialogs; BR4.11 upgrade an older database.

## Contract changes

The routes and shapes in contract-summary.md stand. This Unit's code corrects the wording of `upcoming_bookings` (bookings not yet ended) and adds 404 "Room not found." for a removed room and 503 on `DELETE /api/v1/rooms/{id}`; both are additive.

## Stories implemented

US1.3, US3.1, US3.2 (US1.3 shares the room list with u2-rooms).

## Sources

- unit-of-work.md and unit-of-work-story-map.md (units-generation): the Unit's scope
- stories.md (user-stories): US1.3, US3.1, US3.2
- components.md (domain-design) and contract-summary.md (contract-design)
- entities.md and rules.md of this Unit

## Assumptions & Open Questions

- [open] Bolt 3's PostgreSQL proof is still unmet and no Unit owns PostgreSQL runtime support; this Unit adds only SQLite behaviour.
- [assumption] The remove dialog's exact wording follows the contract note (R-01).
