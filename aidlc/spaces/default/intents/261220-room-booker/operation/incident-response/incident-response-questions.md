# Incident Response Questions

Source: `alarms.md` and `dashboards.md` (observability-setup: the checklist and its High and Low levels), `rollback-runbook.md` (deployment-pipeline), the `reliability-design.md` and `security-design.md` of each Unit (nfr-design). Infrastructure Design was skipped, so there is no infrastructure specification; this stage has no cloud, no Incident Manager, no SSM and no on-call tool to use.

Likely failure modes, worked out from those documents and not asked: the API container unhealthy or stopped; nginx cannot reach the API; the page loads but every list errors; writes queue and answer "The system is busy"; the SQLite file or its volume is damaged or lost; the laptop is off or Docker is not running; a bad deploy. Automated remediation: Compose restarts a stopped container (`restart: unless-stopped`); nothing else is automatic.

## Q1. [Trade] How much data can the team afford to lose, and how fast must it be back?

Why it matters: all the data is one SQLite file in a Docker volume on one laptop. A deploy never touches it, but if the volume or the laptop is lost the data goes with it, and no backup exists today (the rollback answer was to redeploy the last good commit, with no data backup).

A. Accept the risk. No backups: if the volume is lost, rooms and bookings are lost and people re-enter them. Recovery time (RTO) is the few minutes of a rebuild; recovery point (RPO) is "everything since the volume was made". Nothing to build or remember.
B. A hand copy of the volume to a dated file on the laptop once a week, as a line in the checklist, and before any risky deploy. RPO is up to a week, RTO about 15 minutes with the restore steps in the runbook. Protects against a damaged volume, not against losing the laptop.
X. Other (please specify)

[Answer]: B

## Q2. [Design] Who does what when something goes wrong?

Why it matters: the operation rules ask for an escalation path, and nobody is named in the documents. There is no on-call rota for a tool used in office hours.

A. The person at the laptop acts first; if they cannot fix it within the hour, they tell the whole team in the team's usual chat and the team decides. No individual is named, and names can be added later.
B. The person who ran the last deploy owns the incident (they know what changed), with the whole team as the second step after an hour. Still no names recorded.
X. Other (please specify)

[Answer]: B

## Sources

- `dashboards.md` and `alarms.md` (observability-setup): the checklist and severity levels
- `rollback-runbook.md` and `deployment-strategy.md` (deployment-pipeline): the rollback and its data limits
- `reliability-design.md` and `security-design.md` (nfr-design, each Unit): the busy answer, error shapes and no-names rule
- `infrastructure-specification.md` (infrastructure-design): not produced, since Infrastructure Design was skipped
- `phases/operation.md` (Operation rules): runbooks need escalation paths and contacts, and a post-incident review for the two highest levels

## Assumptions & Open Questions

- [assumption] Incidents only matter in office hours (Monday to Friday, 08:00 to 18:00), as the availability target says.
- [open] No contact details exist anywhere in the documents.

## Consolidated Summary Confirmation

- Looks correct
- Request changes

[Answer]: Looks correct
