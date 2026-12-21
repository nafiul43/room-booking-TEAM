# Observability Design: u1-skeleton

| Requirement | Design |
|---|---|
| NFR4.7 | `GET /api/health` is the one health check; the Operation phase uses it for the deploy smoke test and container health check. |
| NFR2.4 | The server's own request log stays on, so a failed request can be found by route and status. An unexpected error is written to the same log with its stack trace (Q1 = A), which the page never shows. |

No metrics system, distributed tracing, correlation ids, alerting rules or dashboards: one process, no target asks for them. SLI/SLO figures, if any, are set in the Operation phase.

## Sources

- observability-requirements.md of this Unit
- [Q1] in nfr-design-questions.md

## Assumptions & Open Questions

None.
