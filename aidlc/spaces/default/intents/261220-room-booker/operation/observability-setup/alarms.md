# Alarms

There is no pager, email service or cloud alarm on one laptop, and the person chose not to build a watcher (Q2 = A). So the "alarms" are a checklist that a person runs, and the thresholds say what counts as trouble. Nothing here notifies anyone by itself.

## Checklist (run at the start of each office day and after every deploy)

| # | Check | Command or place | Healthy | Trouble (look at once) |
|---|---|---|---|---|
| 1 | Containers up and API healthy | `docker compose ps` | `api` running (healthy), `web` running | `unhealthy`, `restarting`, or a service missing |
| 2 | Page works | `http://localhost:8080` | badge "API connected", Rooms list loads | "API not reachable", an error in a list |
| 3 | Recent errors | `docker compose logs --since 24h api` | no lines saying "Unexpected error" and no 5xx answers | any "Unexpected error" line or `HTTP/1.1" 5xx` answer |
| 4 | Busy warnings | same log | none | "busy for room" or "busy for booking" or "busy for room removal" lines: more than a few in a day mean writes are queuing |
| 5 | Disk for the data volume | `docker system df -v` | room to grow | volume or disk nearly full |

## Severity

| Level | Meaning | Who and how fast |
|---|---|---|
| High | the page or API is down (checks 1 or 2 fail) during office hours | the person at the laptop, at once; follow `rollback-runbook.md` if it began after a deploy |
| Low | errors or busy warnings in the log but the page works (checks 3 or 4) | note it and look the same day |

## Thresholds set below the objective

The objective allows about 1 hour of failed checks to be a warning (half the budget, see `slo-config.md`). Any High finding is written down with its time so the half-budget line can be seen coming.

## Known blind spot

Only warnings and errors from the API's own logger reach `docker compose logs`: the busy warnings and the unexpected-error line are visible. The one-line records of a cancelled booking and a removed room are written at the information level, which Python's logging does not show unless the API configures it, and it does not. Python prints only the warning in a quick check of the same logger set up the same way. Those two lines therefore are not in the container log today, although their tests pass (the tests read the log in memory). The checklist does not depend on them. Making them show needs a small code change with a test first, outside this stage.

## Sources

- `reliability-design.md` and `performance-design.md` (nfr-design, each Unit): the busy answer and the health route
- `observability-design.md` and `security-design.md` (nfr-design, each Unit): which lines are logged and that they hold no names
- `monitoring-design.md` and `infrastructure-specification.md` (infrastructure-design): not produced, since Infrastructure Design was skipped
- `observability-setup-questions.md` of this stage: Q2 = A
- `deployment-log.md` and `health-check-report.md` (deployment-execution)

## Assumptions & Open Questions

- [assumption] The person at the laptop runs the checklist; nothing reminds them.
- [open] Two log lines (cancel and removal) do not reach the container log; confirmed with a small Python check of default logging, not by cancelling a booking on the deployed stack.
- [open] No off-machine copy of the logs; they go when the containers are removed.
