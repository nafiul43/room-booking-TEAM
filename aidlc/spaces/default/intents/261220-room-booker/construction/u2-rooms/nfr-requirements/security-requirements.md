# Security Requirements: u2-rooms

There is still no sign-in and no roles; anyone may create a room and the name in `X-User` is trusted, not a security control. This Unit adds the first typed input, so the API must treat it as untrusted.

| ID | Requirement | Source |
|---|---|---|
| NFR2.5 | The API checks a room's name and capacity itself, whatever the page sent: a blank name, a capacity that is not a whole number of at least 1, or a capacity above 2147483647 (the largest whole number PostgreSQL's integer column holds, applied on both databases so they behave alike) is refused with 400 and a clear `detail`, never with a 500. No other limit on length or size is set (Q1 = B); 2147483647 is a technical bound, not a product limit. | BR2.1, BR2.2, [Q1] |
| NFR2.6 | Every database statement that uses a typed value passes it as a parameter, never by joining text into the SQL, so a name such as `x'); DROP TABLE room;--` is saved as plain text. | construction phase rule on validating input, NFR2 |
| NFR2.7 | An `X-User` value that cannot be decoded (for example a broken percent-encoding such as `%E4%`) is treated as no name and the request is still answered normally, never with a 500; a test sends one to `GET /api/v1/rooms` and expects 200. | BR2.6, NFR2 |

Authentication and authorization stay out of scope (docs/vision.md, Out of scope); this is a recorded decision.

## Sources

- requirements.md (requirements-analysis): NFR2, FR1.1
- `rules.md` and `functional-spec.md` of this Unit: BR2.1, BR2.2, BR2.6
- contract-summary.md (contract-design): 400 and 409 on `/api/v1/rooms`
- phases/construction.md: Security guardrails
- [Q1] in nfr-requirements-questions.md: no length or size limits

## Assumptions & Open Questions

None.
