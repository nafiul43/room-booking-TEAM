# Runbooks

Each runbook starts from a finding in the checklist in `alarms.md`. Commands run from the project folder. Backup commands below have not been run; run the weekly copy once soon, to be sure it works.

## R1. A container is stopped, unhealthy or restarting

1. `docker compose ps` and `docker compose logs --since 1h api web`: read why.
2. Compose restarts a stopped container by itself (`restart: unless-stopped`). If it keeps restarting, the log says why; fix that first.
3. Restart it: `docker compose restart api` (or `web`).
4. Run the smoke test in `cd-config.md`.
5. If it began right after a deploy and is not quickly fixed, roll back with `rollback-runbook.md`.

## R2. The page shows "API not reachable", or lists show an error

1. `docker compose ps`: is `api` healthy? If not, go to R1.
2. If `api` is healthy but `web` is not, `docker compose logs web` and look for `[error]` lines naming `api`; then `docker compose restart web`.
3. If both are healthy, open the page again and check the browser is using `http://localhost:8080`, not the dev server.

## R3. Writes queue ("The system is busy")

1. Find the warnings: `docker compose logs --since 24h api`, lines "busy for room", "busy for booking" or "busy for room removal". A few are normal at busy moments; many in a row are not.
2. Look at the load: is one person's page retrying in a loop? Ask them to reload once.
3. If it continues, restart the API: `docker compose restart api`. This drops any waiting write; the people see the busy message and try again.
4. If it returns after a restart, treat it as an incident (see `incident-plan.md`).

## R4. 500 errors, "Unexpected error" in the log

1. Find the route: the log line reads "Unexpected error on /api/...", followed by the stack.
2. If it began after a deploy, roll back (`rollback-runbook.md`).
3. Otherwise note the route and what the person was doing, and treat it as an incident.

## R5. The data looks wrong or is lost (volume damaged, removed or the laptop was rebuilt)

1. Stop writes: `docker compose stop api`.
2. Find the newest weekly copy in the backup folder (R6) and note its date: everything after it is lost.
3. Restore (below), start the API, run the smoke test, and tell the team what date the data is back to.

**Restore** (replace `<file>` with the chosen copy):
`docker run --rm -v room-booking-team_roombooker-data:/data -v "$HOME/roombooker-backups":/backup alpine sh -c "rm -rf /data/* && tar xzf /backup/<file> -C /data"`
then `docker compose start api`.

## R6. Weekly copy of the data (Q1 = B)

Once a week and before any risky deploy:

1. `docker compose stop api` (SQLite keeps recent writes in side files while running, so a copy of a running database can be inconsistent; stopping first avoids that. The page shows "API not reachable" for the minute this takes).
2. `docker run --rm -v room-booking-team_roombooker-data:/data -v "$HOME/roombooker-backups":/backup alpine tar czf /backup/roombooker-$(date +%Y%m%d).tgz -C /data .`
3. `docker compose start api` and check the badge.

The copies go to `~/roombooker-backups` on the laptop, outside the project folder so they are never committed. Keep the last few and delete older ones by hand. A copy on the same laptop is gone if the laptop is lost; copy the newest one to a USB stick or shared drive now and then if that matters.

## Targets (Q1 = B)

| Target | Value |
|---|---|
| Recovery point (RPO) | up to one week of data, or back to the last copy taken before a deploy |
| Recovery time (RTO) | about 15 minutes with the steps above (estimate, not measured) |

## Sources

- `alarms.md` and `dashboards.md` (observability-setup): the findings these runbooks answer
- `rollback-runbook.md` and `cd-config.md` (deployment-pipeline): the rollback and the smoke test
- `reliability-design.md` and `security-design.md` (nfr-design, each Unit): the busy answer and the error behaviour
- `infrastructure-specification.md` (infrastructure-design): not produced, since Infrastructure Design was skipped
- `incident-response-questions.md` of this stage: Q1 = B

## Assumptions & Open Questions

- [assumption] The Compose project keeps the name `room-booking-team`, so the volume is `room-booking-team_roombooker-data` (checked against the running stack).
- [open] The backup and restore commands have not been run.
- [open] The 15 minute restore time is an estimate.
- [open] Nothing reminds anyone to take the weekly copy.
