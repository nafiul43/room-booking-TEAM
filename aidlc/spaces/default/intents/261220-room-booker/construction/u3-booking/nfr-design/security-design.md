# Security Design: u3-booking

| Requirement | Design |
|---|---|
| NFR2.8 | The existing error handlers of u1-skeleton produce `{"detail": ...}`. The booking route reads the body as plain JSON itself, so the refusals of BR3.1 to BR3.7 are 400 (never the framework's 422), 404 for an unknown room, 409 for a clash and 503 for busy. A test checks the shape of each. |
| NFR2.9 | Every statement in `roombooker/db.py` binds its values as parameters; the booking and slot SQL has no pasted text. `"end"` is quoted. A test sends values with quote characters and expects a plain refusal. |
| NFR2.10 | The clash read returns only the start and end of the earliest clashing booking; the 409 message is built from the room name and those times. The user name is never selected. A test checks the message has no user name. |
| NFR3.1 | The Api accepts only `YYYY-MM-DDTHH:MM` and `YYYY-MM-DDTHH:MM:00`, parsed by one function; a value with Z or an offset is refused 400 (BR3.3). A test covers each form. |

No sign-in, encryption or access control is designed (out of scope).

## Sources

- `security-requirements.md` of this Unit (nfr-requirements); `rules.md` BR3.1 to BR3.9
- `contract-summary.md` (contract-design)

## Assumptions & Open Questions

None.
