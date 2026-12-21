# Observability Design: u2-rooms

No new design. The server's request log and the logging of unexpected errors from u1-skeleton (NFR2.4, NFR4.7) cover the room routes: a refused add shows as a 400 or 409 line by route and status. No metrics, tracing or alerts are added.

## Sources

- `observability-requirements.md` of this Unit
- the observability design of u1-skeleton

## Assumptions & Open Questions

None.
