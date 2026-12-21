# Cost Analysis

## Running cost

None in money. The stack runs on the team's own laptop with no cloud account, no hosted database, no registry and no paid service, as the documents set out. No bill exists to analyse, and no cost-explorer or advisor review applies.

| Resource | Where | Cost |
|---|---|---|
| API and web containers | the mob laptop | the laptop's CPU and memory while running; not metered |
| Data volume (SQLite file) | the laptop's disk | the file's size, a few kilobytes to megabytes at this scale |
| Weekly copies | `~/roombooker-backups` | one compressed copy a week; small |
| CI | GitHub Actions on `ubuntu-latest` | not run yet; a small repository's minutes are modest, and the plan's cost on GitHub was not checked |
| Base images | pulled once from public registries | free to pull; they take disk space |

## Where there is something to optimise

- **People's time**: the weekly copy, the daily checklist and the failure notes are manual work (`alarms.md`, `runbooks.md`). That is the real running cost.
- **Disk**: old copies are deleted by hand, and old images pile up on a laptop that builds often (`docker image prune` frees them; not run).
- **Nothing to right-size**: one small API and one nginx on a laptop, with a handful of requests a day.

## Sources

- `deployment-log.md` and `health-check-report.md` (deployment-execution): what runs and where
- `runbooks.md` and `alarms.md` (incident-response, observability-setup): the manual work
- `slo-config.md` (observability-setup): context
- `test-results.md` (performance-validation): not produced, since that stage was skipped

## Assumptions & Open Questions

- [assumption] The laptop is already owned and running; its cost is not charged to this tool.
- [open] GitHub Actions minutes were not checked against the team's plan.
