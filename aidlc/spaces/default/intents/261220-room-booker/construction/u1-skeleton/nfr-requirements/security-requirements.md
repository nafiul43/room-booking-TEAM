# Security Requirements: u1-skeleton

There is no sign-in and no roles by design; the name in `X-User` is trusted and is not a security control. The health route reveals nothing but `{"status": "ok"}`.

| ID | Requirement | Source |
|---|---|---|
| NFR2.1 | Every error is the JSON `{"detail": "<message>"}`, and a message never carries a stack trace, file path or database text. | NFR2, construction phase rule on error handling |
| NFR2.2 | Every route starts with `/api`. | NFR2 |
| NFR6.1 | The database is chosen by the `DATABASE_URL` environment variable and no connection string, password or key is written in code. | NFR6, construction phase rule on secrets |
| NFR2.3 | The health route needs no name and shows no data about rooms, bookings or people. | BR1.1 |

Authentication and authorization are out of scope for this workshop (docs/vision.md, Out of scope); this is a recorded decision, not an omission.

## Sources

- requirements.md (requirements-analysis): NFR2, NFR6, out of scope
- phases/construction.md: Security and Error Handling guardrails
- rules.md of this Unit: BR1.1, BR1.5
- summary confirmed in nfr-requirements-questions.md

## Assumptions & Open Questions

None.
