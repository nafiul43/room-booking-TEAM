# Deployment Strategy

## Strategy: recreate

Stop the running containers and start the new ones from the freshly built images. One laptop has no second copy to switch traffic to, so blue-green, canary and rolling are not used. The page is unavailable for the few seconds the containers restart; for an office room-booking tool run from a mob laptop that is acceptable.

## Steps of a deploy

1. Confirm the `verify` CI job is green for the commit and that the working copy is that commit on `main`.
2. Note the commit id (`git rev-parse HEAD`) as the new "current" version; keep the id of the last good one.
3. Run `docker compose up -d --build` (the API and nginx rebuild; the named volume with the SQLite file is kept).
4. Run the smoke test from `cd-config.md`: health answers ok, the page says "API connected", the Rooms list loads.
5. If the smoke test fails, follow `rollback-runbook.md`.

## Data and upgrades

- The database file stays in its named volume across deploys. A new version upgrades an older database in place when the API starts (BR4.11), and that upgrade is not undone by a rollback.
- Nothing is backed up automatically (Q2 = B). A person who wants a copy before a risky deploy can copy the volume by hand; this is not a step of the pipeline.

## Promotion and approval

One environment, so no promotion tiers. CI green on `main` is the only gate; the person who runs the deploy is the approval.

## Operation-phase rules met here

- Every deployment has rollback steps: `rollback-runbook.md`.
- A smoke test verifies each deployment: `cd-config.md`.
- Traffic-shifting criteria and abort conditions: not applicable, since no blue-green or canary strategy is used.

## Sources

- `ci-config.md` and `quality-gates.md` (ci-pipeline): the gate before a deploy
- `infrastructure-specification.md` and `cicd-pipeline.md` (infrastructure-design): not produced, since Infrastructure Design was skipped
- `docs/technical-environment.md` and `deployment-pipeline-questions.md`: Compose on one laptop, Q1 = A, Q2 = B

## Assumptions & Open Questions

- [assumption] A few seconds of downtime during a deploy is acceptable to the team.
- [accepted] No automatic data backup (Q2 = B).
- [open] Nothing has been deployed yet; Deployment Execution is the stage that runs this.
