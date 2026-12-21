# Observability Setup Questions

Source: `deployment-log.md` and `health-check-report.md` (deployment-execution), the `observability-design.md` and `reliability-design.md` of each Unit (nfr-design) and the Operation phase rules (every service needs a health metric and an error rate metric; an SLO is a percentage over a time window; an alert fires before the SLO is broken).

What exists to watch: two containers on one laptop, no cloud. The API answers `GET /api/health`, writes the server's own request log (route and status) and one log line each for a busy 503, a cancelled booking, a removed room and an unexpected error (no names in any of them). Docker keeps the logs and the container health state. There are no CloudWatch dashboards, X-Ray traces or anomaly models to configure, so the files for those say "not applicable" and why. Settled, so not asked: the golden signals are errors and availability (traffic is a handful of people; latency has no target beyond the 2 second page check); logs are read with `docker compose logs`; there is one service, so no tracing.

## Q1. [Trade] What availability target should the team hold itself to?

Why it matters: the operation rules ask for a number and a window, and alerts are set just below it. It is a tool for one office, used in working hours.

A. 99% of health checks passing during office hours (Monday to Friday, 08:00 to 18:00), over a rolling 30 days. About 2 hours of failed checks allowed in the period.
B. 95% of health checks passing during office hours, over a rolling 30 days. Looser: about 10 hours allowed.
X. Other (please specify)

[Answer]: A

## Q2. [Design] How should the team find out something is wrong?

Why it matters: there is no pager, no email service and no cloud alarm on a single laptop, so every alert needs a person looking, or a small piece of work to build something that tells them.

A. By looking: a short checklist the person at the laptop runs (container health, recent errors in the log, the page's badge). No new code or tools; problems are found when someone looks.
B. A small watcher script in the project that checks health on a schedule and prints or logs a warning. Finds problems sooner, but is new code to write, test and keep running on the laptop.
X. Other (please specify)

[Answer]: A

## Sources

- `deployment-log.md`, `smoke-test-results.md` and `health-check-report.md` (deployment-execution): what is deployed and how it is checked
- `performance-design.md`, `security-design.md`, `reliability-design.md` and `observability-design.md` (nfr-design, each Unit): the log lines and error shapes
- `monitoring-design.md` and `infrastructure-specification.md` (infrastructure-design): not produced, since Infrastructure Design was skipped
- `phases/operation.md` (Operation rules): the SLO, alert and metric rules

## Assumptions & Open Questions

- [assumption] Office hours are Monday to Friday, 08:00 to 18:00, matching the booking hours.
- [open] The one-laptop setup has no off-machine copy of the logs; they are lost if the containers are removed.

## Consolidated Summary Confirmation

- Looks correct
- Request changes

[Answer]: Looks correct
