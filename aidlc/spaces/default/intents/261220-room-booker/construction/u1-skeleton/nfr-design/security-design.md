# Security Design: u1-skeleton

There is no sign-in and no roles, by design. The design protects what can leak.

| Requirement | Design |
|---|---|
| NFR2.1 | Three handlers keep every error in the `{"detail": "<message>"}` shape: (1) an unexpected error answers 500 with the fixed sentence "Something went wrong on the server. Please try again." and the real error goes to the server log only (Q1 = A); (2) a request the framework rejects is turned into one readable sentence, never the framework's list; (3) a route's own refusals use the same shape. No stack trace, file path or database text reaches the page. |
| NFR2.2 | Every route is registered under the `/api` prefix; a test lists the routes and fails if one lacks it. |
| NFR2.3 | The health route reads no header and returns only `{"status": "ok"}`. |
| NFR6.1 | The database location comes from the `DATABASE_URL` environment variable; nothing secret is written in code or committed. |

No encryption, security headers or input-validation library is added: there is nothing sensitive in this Unit. Input checks arrive with the routes that take input.

## Sources

- security-requirements.md of this Unit; rules.md BR1.1 and BR1.5
- [Q1] in nfr-design-questions.md

## Assumptions & Open Questions

None.
