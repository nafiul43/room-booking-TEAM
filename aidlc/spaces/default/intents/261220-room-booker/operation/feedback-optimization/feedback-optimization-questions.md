# Feedback and Optimization Questions

Source: the Operation documents (`slo-config.md`, `alarms.md`, `dashboards.md`, `deployment-log.md`, `incident-plan.md`) and what the build and deploy turned up.

The product has been running for minutes, so there is no usage or SLO data to read: the SLO report says so. Cost, drift and toil are answered from the setup itself and are not asked: no cloud means no cloud bill; the running containers match the Compose file; the toil is the weekly copy and the checklist, both manual by choice.

Open items collected from the whole run (each is written up in `feedback-loop.md`):

- PostgreSQL: the API cannot use it, so the document's PostgreSQL deploy and the proof of the no-overlap rule on PostgreSQL are both missing.
- Cancel and room-removal log lines do not reach the container log.
- Nothing is committed to git; CI has never run.
- Stretch stories (free times, find a room) were never planned.
- Escalation names and the team chat are blank; the weekly copy has no reminder.
- The page was only checked in jsdom and by one person's look at it; a fuller walk-through (book, see, cancel, remove a room) on the deployed stack was not done.

## Q1. [Trade] What should the next round of work start with?

Why it matters: these are all real, and they do not all fit in one go. The answer becomes the first item in the feedback document that starts the next cycle.

A. Put the work in git first: commit it and open a pull request so CI runs for the first time and the project has a commit to roll back to. Small, and it makes the other items safer.
B. Fix the missing cancel and removal log lines (a small code change, test first), so those actions can be traced in the deployed stack.
C. Build PostgreSQL support into the API, so the deploy matches the document and the no-overlap rule can be proven on PostgreSQL.
X. Other (please specify)

[Answer]: A

## Sources

- `slo-config.md`, `alarms.md` and `dashboards.md` (observability-setup): what is measured
- `deployment-log.md` (deployment-execution): what is running
- `incident-plan.md` (incident-response): the open contacts and the weekly copy
- `build-and-test-summary.md` and `cross-unit-traceability.md` (build-and-test): the PostgreSQL gap
- `test-results.md` (performance-validation): not produced, since Performance Validation was skipped for lack of any performance target

## Assumptions & Open Questions

- [assumption] The person at the laptop is the one who decides what comes next.
- [open] No real usage data exists yet.

## Consolidated Summary Confirmation

- Looks correct
- Request changes

[Answer]: Looks correct
