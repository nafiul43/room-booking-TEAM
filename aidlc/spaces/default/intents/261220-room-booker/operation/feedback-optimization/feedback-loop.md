# Feedback Loop

What this build learned, as input to the next round. The person chose to start with item 1 (Q1 = A).

## What was built

Room Booker as described in `docs/vision.md`: create, list and remove rooms; book a half-hour slot with the database refusing any overlap and a clear 409; see your own bookings and cancel one; web pages for all of it. Four Units, 69 backend and 44 frontend tests, a CI workflow, Docker files and a running Compose stack on port 8080 (SQLite). The two stretch stories were not planned.

## Next round, in the person's order

1. **Commit the work and open a pull request** (first, Q1 = A). Nothing is in git yet, CI has never run, and the running version and the rollback runbook both need a commit. Review what should and should not be committed first (for example the `backend/roombooker.egg-info` folder and the Docker volume are generated; the repository's `.gitignore` is the person's file).
2. **Fix the missing cancel and room-removal log lines.** Information-level logging is not turned on in the API, so only warnings and errors reach `docker compose logs` (`alarms.md`). A small change with a test first.
3. **Build PostgreSQL support into the API.** The document names PostgreSQL for the deploy, the Store only speaks SQLite, and the no-overlap rule has never been proven on PostgreSQL (AC2.2.4, FR2.2, FR4.5 in `cross-unit-traceability.md`). The largest item; a new Unit's worth of work, ending with a PostgreSQL CI job.
4. **The stretch stories** (US5.1 free times, US5.2 find a room), if wanted.

## Smaller items to tidy

- Fill in the names and the chat channel in `escalation-matrix.md`; agree who takes the weekly copy and who keeps the failure notes.
- Run the weekly copy and restore commands once to prove they work.
- Do a fuller walk-through on the deployed stack: add a room, book it, see it under My bookings, cancel, remove the room.
- Check the page in a real browser; all page tests ran in jsdom.
- Correct the wording in `cd-config.md` and `deployment-strategy.md` about who wrote the Docker files.
- Align Node and Python with the documents (Node 22 and Python 3.14 here, 24 and 3.12 documented and used in CI), and look at the six `npm audit` findings in development tools.
- Make the `verify` CI job a required check on `main` once it has run.

## What the process showed

- Several design reviews found real problems before code was written (a booking racing a room removal, a stale contract wording), and fixing them early was cheap.
- The PostgreSQL gap was visible from the first Unit and needed a person's decision more than once; it is better decided up front next time.
- The Docker files and the deploy had no owner in the plan until the deploy stage found the gap.

## Sources

- `slo-report.md`, `cost-analysis.md` and `drift-report.md` of this stage
- `dashboards.md`, `alarms.md` and `slo-config.md` (observability-setup)
- `deployment-log.md` (deployment-execution)
- `incident-plan.md` (incident-response)
- `cross-unit-traceability.md` and `build-and-test-summary.md` (build-and-test)
- `load-test-results` (performance-validation): not produced, since that stage was skipped for lack of any performance target

## Assumptions & Open Questions

- [assumption] The order after item 1 is the one in this list; the person only chose the first.
- [open] Whether the stretch stories are wanted at all.
