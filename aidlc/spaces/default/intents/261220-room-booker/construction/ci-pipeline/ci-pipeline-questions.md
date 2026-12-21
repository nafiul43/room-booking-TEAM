# CI Pipeline Questions

Source: `docs/technical-environment.md` already names the tool and the gate: GitHub Actions running `make verify` and building both images on every push; `team.md` says changes reach `main` by pull request with a green `make verify`. The CI tool, the branch rule and the main gate are settled by those. The images need Dockerfiles, which are Operation work, so the image build joins CI there. No image registry is named: the images are built on the team's laptop and not pushed anywhere. One point is open: the PostgreSQL gap that Build and Test found (AC2.2.4).

## Q1. [Trade] Should CI also prove the no-overlap rule on PostgreSQL?

Why it matters: the rule that the database refuses a second booking of a half-hour is proven on SQLite only. The PostgreSQL test is written and has never run, because there is no PostgreSQL on this machine and Docker is not allowed for local work. GitHub's own build machines can start a PostgreSQL for the test, so CI is the one place it can run before the deploy.

A. Add a second CI job with a PostgreSQL service that installs the `postgres` extra and runs `test_bookings_postgres.py`; a failure blocks the merge. This proves only the overlap constraint on PostgreSQL, not the whole API (the Store still has no PostgreSQL support).
B. Keep CI to `make verify` only. The PostgreSQL proof stays unmet and is carried to Operation as an accepted gap.
X. Other (please specify)

[Answer]: B

## Sources

- `docs/technical-environment.md`: the Deployment section (GitHub Actions, `make verify`, both images)
- `build-and-test-summary.md` and `cross-unit-traceability.md` (build-and-test): the PostgreSQL gap, AC2.2.4
- `team.md` (practices-discovery): branch rule and `make verify`
- `code-summary.md` of u3-booking (code-generation): the written PostgreSQL test

## Assumptions & Open Questions

- [assumption] CI runs on every push and every pull request to `main`, as the document says.
- [open] The image build step waits for the Dockerfiles in Operation.
