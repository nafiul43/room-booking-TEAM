# Observability Requirements: u2-rooms

No new requirement. The server's own request log and the logging of unexpected errors (NFR2.4 and NFR4.7, set in u1-skeleton) already cover `POST` and `GET /api/v1/rooms`: a failed request can be found by route and status. No metrics, tracing or alerts are required.

## Sources

- requirements.md (requirements-analysis): NFR2
- `functional-spec.md` and `rules.md` of this Unit
- the NFR requirements of u1-skeleton: NFR2.4 and NFR4.7

## Assumptions & Open Questions

None.
