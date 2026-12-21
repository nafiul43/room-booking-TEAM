# Performance Requirements: u4-my-bookings

No speed target beyond what u1-skeleton set. The lists are small (one office), so no extra limit is needed.

| ID | Requirement | Source |
|---|---|---|
| NFR1.7 | Cancelling a booking and removing a room each happen in one step: either the whole change is saved or none of it. Removing a room never leaves the room marked removed with some of its unended bookings still in place, and never the reverse. A test removes a room that has bookings and checks both parts. | NFR1, BR4.5, BR4.6 |
| NFR1.8 | Cancel and Remove wait for the write turn up to the same 5 seconds as booking, then answer 503 `{"detail": "The system is busy. Please try again."}`. A test with a held write checks the 503 for each. | NFR1.5 of u3-booking, BR4.5, BR4.6 |
| NFR1.9 | Cancelling frees the half-hours at once: the same room and times can be booked again straight after. A test cancels and re-books. | NFR1, BR4.5 |

## Sources

- `requirements.md` (requirements-analysis): NFR1
- `rules.md` and `functional-spec.md` of this Unit (functional-design): BR4.5, BR4.6
- `contract-summary.md` (contract-design): the 204, 403, 404 answers
- [Q1] in nfr-requirements-questions.md

## Assumptions & Open Questions

None.
