# Performance Design: u4-my-bookings

No speed target exists, so only the one-step and waiting behaviour is designed.

| Requirement | Design |
|---|---|
| NFR1.7 | Cancel is one statement that deletes the booking row; its slot rows go with it through the cascade. Room removal runs in one transaction: delete the room's unended bookings, then set `removed_at`. Either both happen or neither. Tests remove a room with bookings and check both parts. |
| NFR1.8 | Cancel and removal take the write turn first (SQLite `BEGIN IMMEDIATE`, 5 second wait) exactly as booking does in u3-booking. A held turn that does not free in time raises the same `StoreBusy`, which the Api maps to the fixed 503 sentence. |
| NFR1.9 | The cascade deletes the slot rows in the same step as the booking row, so the unique room and half-hour pair is free the moment the cancel commits. A test cancels then re-books. |

## Sources

- `performance-requirements.md` of this Unit (nfr-requirements)
- `rules.md` and `functional-spec.md` of this Unit (functional-design): BR4.5, BR4.6
- `performance-design.md` of u3-booking is the pattern for the write turn

## Assumptions & Open Questions

None.
