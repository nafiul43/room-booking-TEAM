# Scalability Design: u1-skeleton

One process, one database, one office. No scaling design is needed and none is added.

| Requirement | Design |
|---|---|
| NFR6.2 | The health route does no database work, so it stays the same speed however large the data grows. |

No load balancing, partitioning, queues or capacity thresholds; the API holds no state in memory between requests, so a second process could be started later without redesign.

## Sources

- scalability-requirements.md of this Unit

## Assumptions & Open Questions

None.
