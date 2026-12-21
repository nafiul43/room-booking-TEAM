# Log Queries

Logs are read with Docker, from the project folder. Retention is whatever Docker keeps for the container: nothing is aggregated or copied elsewhere, and the logs are lost when the containers are removed. The API's logs never carry a person's name (NFR2.16, NFR2.11, NFR2.8).

| Question | Query |
|---|---|
| What happened in the last day | `docker compose logs --since 24h api` |
| Any 5xx answers | `docker compose logs --since 24h api` and look for `HTTP/1.1" 5` in the lines |
| Any unexpected error | the same log, lines starting `ERROR` with "Unexpected error on" and the route |
| Is the API queuing writes | lines with "busy for room", "busy for booking" or "busy for room removal" (a warning each time a booking, cancel or removal waited 5 seconds and failed) |
| Did a deploy start cleanly | `docker compose logs api` and look for "Application startup complete" |
| Is nginx failing to reach the API | `docker compose logs web` and look for `[error]` lines mentioning `api` |
| Health history | `docker inspect --format '{{json .State.Health}}' room-booking-team-api-1` |

## Not available yet

The cancel and room-removal records ("Cancelled booking N ...", "Removed room N ...") are not in the container log, because the API does not turn on information-level logging (see `alarms.md`). Until that is fixed, a cancelled booking or a removed room cannot be found in the log.

## Sources

- `observability-design.md` and `security-design.md` (nfr-design, each Unit): the log lines and the no-names rule
- `monitoring-design.md` and `infrastructure-specification.md` (infrastructure-design): not produced, since Infrastructure Design was skipped
- `deployment-log.md` (deployment-execution): the container names and the start-up lines

## Assumptions & Open Questions

- [assumption] The Compose project keeps its default container names (`room-booking-team-api-1` follows from the folder name).
- [open] The query that looks for 5xx answers matches the uvicorn access log format seen in the deploy log, not a documented guarantee.
