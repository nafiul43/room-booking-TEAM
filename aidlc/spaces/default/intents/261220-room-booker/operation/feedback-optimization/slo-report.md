# SLO Report

## Objective being reported on

99% of health checks pass during office hours, over a rolling 30 days (`slo-config.md`).

## Result so far

**No data.** The stack was deployed minutes before this report and nobody has taken health-check notes yet, so the share of passing checks, the error budget used and the burn rate are not known. The only observations are from the deploy: the API container reported healthy and its log showed two 200 answers from its own health check, and one person confirmed that the page showed "API connected" and the Rooms list loaded (`smoke-test-results.md`).

| Measure | Value |
|---|---|
| Window | rolling 30 days from the deploy |
| Checks recorded | none yet |
| Error budget | about 2 hours 12 minutes; used: unknown |
| Burn rate | unknown |

## What would make this report real

1. Someone runs the checklist in `alarms.md` each office day and notes any failed check with its time.
2. At the end of 30 days the failures are added up against the 2 hours 12 minutes.
3. This report is written again with those numbers.

## Gaps in what is measured

- The health route does no database work, so a passing check says nothing about the database file.
- The container log does not show cancelled bookings or removed rooms (`alarms.md`, known blind spot).
- No load, speed or latency target exists, and Performance Validation was skipped for that reason.

## Sources

- `slo-config.md`, `alarms.md` and `dashboards.md` (observability-setup): the objective and the checklist
- `deployment-log.md`, `smoke-test-results.md` and `health-check-report.md` (deployment-execution): the only observations
- `incident-plan.md` (incident-response): how incidents would be counted
- `test-results.md` (performance-validation): not produced, since that stage was skipped

## Assumptions & Open Questions

- [open] Who keeps the failure notes, and where, is not agreed.
