# Performance Requirements: u3-booking

No speed or load target is set by the documents or the person. The only time bound is the wait in NFR1.5.

| ID | Requirement | Source |
|---|---|---|
| NFR1.6 | A booking of at most one business day (08:00 to 18:00) writes at most 20 slot rows, so no batching or tuning is needed. | BR3.4, BR3.5 |

Response-time, throughput and load targets: not required.

## Sources

- requirements.md (requirements-analysis): NFR1
- `rules.md` of this Unit (functional-design): BR3.4, BR3.5
- [Q1] in nfr-requirements-questions.md

## Assumptions & Open Questions

None.
