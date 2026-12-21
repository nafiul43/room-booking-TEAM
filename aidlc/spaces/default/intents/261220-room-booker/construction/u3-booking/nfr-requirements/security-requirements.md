# Security Requirements: u3-booking

There is no sign-in. The name comes from the `X-User` header and is trusted as typed.

| ID | Requirement | Source |
|---|---|---|
| NFR2.8 | Every booking refusal, including the 503 busy answer, is JSON `{"detail": "<message>"}`, and the route is `/api/v1/bookings`. A test checks the shape of each refusal. | NFR2, BR3.1 to BR3.9, NFR1.5 |
| NFR2.9 | All SQL uses bound parameters, never text pasted into a statement; the column `end` is quoted. A test sends a room id and times with quote characters and expects a plain refusal, no database error. | BR3.3, BR3.8 |
| NFR2.10 | The 409 message carries the taken times and the room name only, never the name of the person who holds it. A test checks the message has no user name. | [Q3] of the functional design, BR3.9 |
| NFR3.1 | Times are local ISO 8601 text with no time zone; a value with Z or +hh:mm is refused with 400 (BR3.3). A test covers each. | NFR3, BR3.3 |

Authentication, authorisation, encryption and data-protection requirements: not required, as sign-in is out of scope.

## Sources

- requirements.md (requirements-analysis): NFR2, NFR3
- `rules.md` of this Unit (functional-design): BR3.1 to BR3.9
- [Q1] in nfr-requirements-questions.md

## Assumptions & Open Questions

None.
