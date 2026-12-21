# Reliability Requirements: u1-skeleton

No availability target is set by the requirements; a workshop app on one laptop has none. What matters here is that the page tells the truth when the API is down.

| ID | Requirement | Source |
|---|---|---|
| NFR4.5 | When the API is down or slow, the page still loads and shows "API not reachable"; it never shows a blank page or a raw error. | BR1.3, AC4.2.2 |
| NFR4.6 | The page asks for health once per load and does not retry on its own. | BR1.4, [Q2] |
| NFR6.3 | If no `DATABASE_URL` is set the API uses SQLite, so a fresh checkout starts without setup. | NFR6 |

Backup and recovery, fault tolerance and graceful degradation beyond the above: not required.

## Sources

- requirements.md (requirements-analysis): NFR4, NFR6
- rules.md and functional-spec.md of this Unit
- [Q1] in nfr-requirements-questions.md: no availability target is set

## Assumptions & Open Questions

None.
