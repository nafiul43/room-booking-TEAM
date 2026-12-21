# Reliability Design: u1-skeleton

| Requirement | Design |
|---|---|
| NFR4.5 | The page never depends on the API to load: it renders the shell first, then asks for health. A refused or timed-out request sets the badge to "API not reachable"; no uncaught error reaches the page. |
| NFR4.6 | One health request per page load, with no automatic retry. A reload asks again. |
| NFR6.3 | With no `DATABASE_URL`, the Store opens a SQLite file, so a fresh checkout starts with no setup. |

No circuit breaker, retry policy with backoff, failover or backup is designed: one process, no outside calls, and no data stored by this Unit. Backup and rollback of booking data are Operation concerns.

## Sources

- reliability-requirements.md of this Unit; rules.md BR1.3 and BR1.4

## Assumptions & Open Questions

None.
