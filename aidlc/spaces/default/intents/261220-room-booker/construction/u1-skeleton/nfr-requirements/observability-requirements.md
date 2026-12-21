# Observability Requirements: u1-skeleton

The health route is the one health check of the system; the badge shows it to people. No metrics, tracing or alerting system is in scope for a workshop app.

| ID | Requirement | Source |
|---|---|---|
| NFR4.7 | `GET /api/health` is the single health check; later Operation work (deploy smoke test, container health check) uses it. | FR4.6, phases/operation.md |
| NFR2.4 | The API's standard request log (the server's own) stays on, so a failed request can be found by route and status. | NFR2 |

SLI/SLO definitions, dashboards and alert thresholds are defined in the Operation phase if at all; none is set here.

## Sources

- requirements.md (requirements-analysis): FR4.6, NFR2
- phases/operation.md: health metric guardrail
- summary confirmed in nfr-requirements-questions.md

## Assumptions & Open Questions

None.
