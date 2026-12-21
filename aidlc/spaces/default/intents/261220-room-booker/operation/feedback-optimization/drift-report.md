# Drift Report

No configuration drift tool exists (no cloud, no Config service), and there is no infrastructure design to compare with because Infrastructure Design was skipped. The comparison is between what the deploy documents say and what is running, read on the day of this report.

| Item | Document says | Running | Drift |
|---|---|---|---|
| Services | `api` and `web` (`cd-config.md`) | `api` running (healthy), `web` running | none |
| Port | 8080 for the web page | `0.0.0.0:8080->80` | none |
| Database | SQLite in a named volume (Q1 = A) | volume `room-booking-team_roombooker-data` present | none |
| PostgreSQL | the original document names it; the person chose SQLite for now | not deployed | a decided departure from the document, not drift |
| Deploy method | `docker compose up -d --build` from an up-to-date `main` after green CI | built from an uncommitted working copy; CI has never run | yes, once: there is no commit or CI run behind the running version |
| Docker files | to be written by Environment Provisioning (`cd-config.md`) | written by Deployment Execution; Environment Provisioning was skipped | the documents were not corrected |

## Uncommitted work

`git status` shows the whole project untracked or modified and nothing committed beyond the initial commit: the backend, frontend, Makefile, Compose and Docker files, the CI workflow and the record under `aidlc/`. Until it is committed, the running version has no commit id and `rollback-runbook.md` has nothing to roll back to.

## Sources

- `cd-config.md` and `deployment-strategy.md` (deployment-pipeline): what the deploy should be
- `deployment-log.md` (deployment-execution): what was done
- `ci-config.md` (ci-pipeline): CI that has not run
- `infrastructure-specification.md` (infrastructure-design): not produced, since Infrastructure Design was skipped

## Assumptions & Open Questions

- [assumption] "Running" was read from `docker compose ps` and `git status` on the day of the report; no deeper inspection of the images was made.
- [open] The wording in `cd-config.md` and `deployment-strategy.md` about who writes the Docker files is out of date.
