# SLO Configuration

## Service level indicator

**Availability**: the share of health checks that pass. A check is `GET http://localhost:8080/api/health` answering `{"status": "ok"}` through nginx. The Compose health check on the API container also calls it every 5 seconds from inside.

## Objective (Q1 = A)

99% of health checks pass during office hours (Monday to Friday, 08:00 to 18:00), over a rolling 30 days.

| Quantity | Value |
|---|---|
| Office hours in 30 days | about 22 weekdays x 10 hours = about 220 hours |
| Error budget | 1% = about 2 hours 12 minutes of failed checks in the window |
| Warning level | a person sees the budget half used (about 1 hour of failures) |
| Out-of-hours | not counted; the stack may be down at night or while the laptop is closed |

## How it is measured

There is no metrics store. The measure is kept by the checklist in `alarms.md`: whoever runs it notes any failed health check with the time. At the end of each 30 days the notes are added up. Docker's own `docker compose ps` and `docker inspect` health history show the API container's state over the recent past, which can back up the notes.

## Other indicators, no objective

| Indicator | How to read it | Target |
|---|---|---|
| Errors | count of 5xx answers in `docker compose logs api` | none set; any 5xx is looked at |
| Page check | the badge says "API connected" within 2 seconds (NFR4.3) | the page's own rule |

## Error budget policy

When the 2 hours 12 minutes are used up in a window, the team stops adding features until the cause of the failures is fixed and a deploy passes the smoke test.

## Sources

- `performance-design.md`, `security-design.md` and `reliability-design.md` (nfr-design, each Unit): the health route, the 2 second page check, the 503 busy answer
- `monitoring-design.md` and `infrastructure-specification.md` (infrastructure-design): not produced, since Infrastructure Design was skipped
- `observability-setup-questions.md` of this stage: Q1 = A
- `phases/operation.md`: SLOs are a percentage over a time window

## Assumptions & Open Questions

- [assumption] About 22 weekdays in 30 days, and every office day is a normal working day.
- [open] Nobody has agreed who keeps the failure notes or when they are totalled.
- [open] The health route does no database work (NFR6.2), so a passing check does not prove the database is usable.
