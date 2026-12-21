# Tech Stack Decisions: u3-booking

No new library is chosen. The stack is fixed by docs/technical-environment.md and the team's rules. This Unit adds only:

| Area | Choice | Why |
|---|---|---|
| Booking and slot tables | Plain SQL, a unique room and half-hour pair, foreign keys with ON DELETE CASCADE, in `roombooker/db.py` | team rule: plain SQL with a constraint, no ORM; [Q1] of the functional design |
| SQLite foreign keys | Switched on for every connection Store opens | BR3.12 |
| Wait when busy | A 5 second wait for the database lock, then 503 | [Q1] = A |
| PostgreSQL overlap test | Written, self-skips without the optional `psycopg` extra and a `TEST_POSTGRES_URL` | [Q2] of the functional design |

Everything else (FastAPI, `sqlite3`, httpx, pytest, ruff, React 18 with Vite in plain JavaScript, Vitest, one stylesheet, `make verify`) is as in u1-skeleton.

## Sources

- docs/technical-environment.md and team.md / project.md rules
- requirements.md (requirements-analysis): NFR1, NFR6
- `rules.md` and `functional-spec.md` of this Unit (functional-design)
- [Q1] in nfr-requirements-questions.md

## Assumptions & Open Questions

- [open] The `psycopg` extra is not installed here and no PostgreSQL exists on this machine (see reliability-requirements.md).
