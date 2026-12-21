# Dashboards

No dashboard tool is set up: there is no cloud account, no CloudWatch and no Grafana, and a dashboard for a handful of people on one laptop would cost more to keep than it tells. The "dashboard" is the one screen below, assembled from what Docker and the page already show.

| What to see | Where | Signal |
|---|---|---|
| Are both containers up and the API healthy | `docker compose ps` | availability (the SLO indicator, `slo-config.md`) |
| Does the page work for a person | `http://localhost:8080`, badge and Rooms list | availability from the user's side |
| Are there errors | `docker compose logs --since 24h api` for 5xx answers and "Unexpected error" | errors |
| Is the API queuing writes | the same log, "busy" warnings | saturation |
| Traffic | the request lines in the same log (`POST /api/v1/bookings 201`) | traffic (a handful of requests a day; no target) |
| Latency | the page's own 2 second health check (NFR4.3); no per-request timing is logged | no target beyond that |

Operation rules ask for at least one health metric and one error rate metric: the health metric is the container health in `docker compose ps`, and the error rate is the count of 5xx answers in the log.

## Sources

- `performance-design.md`, `security-design.md` and `reliability-design.md` (nfr-design, each Unit): the signals the app produces
- `monitoring-design.md` and `infrastructure-specification.md` (infrastructure-design): not produced, since Infrastructure Design was skipped
- `slo-config.md` and `alarms.md` of this stage

## Assumptions & Open Questions

- [assumption] A text checklist is enough for one office; a dashboard tool can be added if usage grows.
- [open] No request timing is logged, so latency cannot be read from the log.
