# Rollback Runbook

## When to roll back

Roll back when, after a deploy, any of these is true:

- `GET http://localhost:8080/api/health` does not answer `{"status": "ok"}` within a few seconds of the containers starting.
- The page does not load, or does not show "API connected".
- The Rooms list shows an error instead of a table or the empty message.
- Booking a room or cancelling a booking gives a 500 or the "something went wrong" sentence.

## How (Q2 = B: redeploy the last good commit)

1. Find the last good commit id (the one noted before the deploy; otherwise `git log` and pick the last commit that had a green `verify` job and a good deploy).
2. Check it out in the project folder: `git checkout <commit id>`.
3. Rebuild and restart: `docker compose up -d --build`.
4. Run the smoke test from `cd-config.md`.
5. Go back to `main` afterwards with `git checkout main` so the working copy is not left on an old commit, and put the faulty change on a fix branch for a pull request.

Rollback takes as long as a rebuild (a few minutes). No images are saved, so there is no quicker path.

## What a rollback does to the data

- The SQLite file lives in a named volume that a rebuild keeps. Rolling back does not touch it, and nothing is backed up automatically, so a rollback restores code, never data.
- A newer version upgrades the database in place when it starts (a "removed" mark on rooms and a changed room-name index). An older version still runs on that database. An older version that predates the room removal feature does not know the removed mark, so a room removed under the newer version can show again in its list. Their bookings were cancelled by the removal and do not come back.
- If the data itself is damaged, there is no automatic way back. Copy the volume by hand before a risky deploy if that matters.

## Escalation

No names or contacts are given in the documents. The person who ran the deploy owns the rollback; if they cannot fix it, the rest of the team on the mob laptop decides. Add real contacts here when the team names them.

## After a rollback

Write down what failed, when, and what was rolled back to, in the pull request that fixes it. A short post-incident note is enough for this size of tool.

## Sources

- `deployment-strategy.md` and `cd-config.md` of this stage: the deploy steps and smoke test
- `ci-config.md` and `quality-gates.md` (ci-pipeline): what a green commit means
- `infrastructure-specification.md` and `cicd-pipeline.md` (infrastructure-design): not produced, since Infrastructure Design was skipped
- `team.md` (practices-discovery): rollback to be defined in Operation; `deployment-pipeline-questions.md`: Q2 = B

## Assumptions & Open Questions

- [assumption] The team can check out an older commit on the mob laptop without losing uncommitted work.
- [assumption] The statement about an older version showing removed rooms follows from the design (the removed mark is a new column that older code does not filter on); it has not been run.
- [open] Escalation contacts are not named.
