# Scalability Requirements: u1-skeleton

No inception NFR sets a load or growth target, so none is invented. The users are the staff of one office, with meetings of 2 to 20 people (docs/vision.md). One API process and one database are enough, and the deploy is one laptop (NFR5, built in Operation).

| ID | Requirement | Source |
|---|---|---|
| NFR6.2 | The health route does no database work, so it stays fast however large the data grows. | BR1.1, NFR6 |

Scaling triggers, capacity planning and data growth plans: none, by the same reasoning.

## Sources

- requirements.md (requirements-analysis): NFR5, NFR6
- docs/vision.md: users and size
- [Q1] in nfr-requirements-questions.md: no load target is set

## Assumptions & Open Questions

None.
