# Security Requirements: u4-my-bookings

There is no sign-in. The name comes from the `X-User` header and is trusted as typed, so "owner" means "the same name" (ignoring capitals and edge spaces).

| ID | Requirement | Source |
|---|---|---|
| NFR2.12 | Every refusal of the list, cancel and remove routes is JSON `{"detail": "<message>"}`: 400, 403 and 404 as the rules say, and 503 when busy. A test checks the shape of each. | NFR2, BR4.1, BR4.4, BR4.6 |
| NFR2.13 | The My bookings list never contains a booking made under another name, and cancel refuses another name with 403 and keeps the booking. The owner check comes before the ended check. A test uses two names, including the same name in other capitals. | BR4.2, BR4.3, BR4.4 |
| NFR2.14 | All SQL in this Unit uses bound parameters. A test sends a name and an id with quote characters and expects a plain refusal or an empty list, never a database error. | NFR2, BR4.1, BR4.4 |
| NFR2.15 | The room list shows only a count of upcoming bookings, never the names or times of other people's bookings. A test checks the room list has no other booking field. | BR4.8 |

Authentication, encryption and data-protection requirements: not required, as sign-in is out of scope.

## Sources

- `requirements.md` (requirements-analysis): NFR2
- `rules.md` of this Unit (functional-design): BR4.1 to BR4.8
- `contract-summary.md` (contract-design): the error shape and the count
- [Q1] in nfr-requirements-questions.md

## Assumptions & Open Questions

None.
