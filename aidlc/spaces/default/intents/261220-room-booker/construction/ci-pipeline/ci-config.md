# CI Configuration

## Summary

GitHub Actions runs one job, `verify`, on every push and on every pull request to `main`. It installs with `make setup` and runs `make verify`, the same single check the team runs locally (ruff, backend tests, frontend tests, frontend build). The workflow is `.github/workflows/ci.yml`. It has never run: nothing has been pushed, and this machine cannot run GitHub Actions.

## Choices

| Item | Choice | Why |
|---|---|---|
| CI tool | GitHub Actions | `docs/technical-environment.md` names it |
| Triggers | every push; pull requests to `main` | the document says every push; `team.md` says changes reach `main` by pull request |
| Runner | `ubuntu-latest` | no local services are needed; SQLite is a file |
| Python | 3.12 | the documented minimum; `make setup` picks `python3.12` when present |
| Node | 24 | the version the document names (here Node 22 is installed, and the build passes on it) |
| Install | `make setup`, with the npm cache keyed on `frontend/package-lock.json` | the same step a new teammate runs |
| Check | `make verify` | one command, no manual step (NFR4.4) |
| Artifact registry | none | the images are built on the team's laptop and not pushed (Operation) |
| Image build | not yet | it needs the Dockerfiles that Operation writes; it joins this workflow then |
| PostgreSQL job | not added | the person chose "make verify only" (Q1 = B) |

## What the workflow does not do

- It does not run the PostgreSQL overlap test, so the no-overlap rule stays unproven on PostgreSQL (see `quality-gates.md`).
- It does not deploy anything.

## Sources

- `build-and-test-summary.md`, `test-results.md` (build-and-test) and `code-summary.md` of each Unit (code-generation): the commands and the PostgreSQL gap
- `docs/technical-environment.md`: CI and deploy wording
- `ci-pipeline-questions.md` of this stage: Q1 = B

## Assumptions & Open Questions

- [assumption] Action versions `checkout@v4`, `setup-python@v5` and `setup-node@v4` are current; they were not checked against a live run.
- [open] The workflow has never run; the first push will show whether Node 24 and Python 3.12 pass where 3.14 and 22 did here.
