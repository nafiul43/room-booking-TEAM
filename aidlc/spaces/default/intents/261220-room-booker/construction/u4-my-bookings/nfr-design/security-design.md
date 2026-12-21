# Security Design: u4-my-bookings

| Requirement | Design |
|---|---|
| NFR2.12 | The three new routes raise `HTTPException` with the fixed sentences of BR4.1, BR4.4 and BR4.6, so the existing handler returns `{"detail": ...}`. A busy store is mapped to the fixed 503 sentence in the same place booking does it. |
| NFR2.13 | The Api trims the `X-User` name and Store compares it to the stored name with the same fold as rooms (`_fold`). The list query filters on the folded name. Cancel checks existence, then owner (403), then ended (404), in that order. |
| NFR2.14 | Every statement in Store uses `?` placeholders. A route id that is not an integer is answered 404 before it reaches Store. |
| NFR2.15 | The room list query returns the room fields plus one number, `upcoming_bookings`, computed by a count over bookings; no booking field is selected. |

Authentication and encryption: not designed, as sign-in is out of scope.

## Sources

- `security-requirements.md` of this Unit (nfr-requirements)
- `rules.md` of this Unit (functional-design): BR4.1 to BR4.8
- `security-design.md` of u3-booking is the pattern for error mapping

## Assumptions & Open Questions

None.
