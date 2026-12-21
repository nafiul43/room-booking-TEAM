# Observability Requirements: u3-booking

Not required beyond what u1-skeleton set: an unexpected error answers the fixed 500 sentence and the details are logged by the server.

| ID | Requirement | Source |
|---|---|---|
| NFR2.11 | The 503 busy answer is logged once per occurrence with the room id. A test checks the log line when the busy answer is returned. | NFR1.5 |

## Sources

- requirements.md (requirements-analysis): NFR2
- the NFR requirements of u1-skeleton
- [Q1] in nfr-requirements-questions.md

## Assumptions & Open Questions

None.
