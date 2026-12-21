# Scalability Design: u2-rooms

| Requirement | Design |
|---|---|
| NFR4.10 | `GET /api/v1/rooms` runs one query and returns every room in one answer, with no paging. A test with 25 rooms expects all 25. |

No partitioning, cache or capacity threshold: an office has a short list of rooms.

## Sources

- `scalability-requirements.md` of this Unit; `rules.md` BR2.5

## Assumptions & Open Questions

None.
