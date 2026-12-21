# Tech Stack Decisions: u2-rooms

No new choice is made. The stack is fixed by docs/technical-environment.md and the team's rules and was recorded in u1-skeleton. This Unit adds only:

| Area | Choice | Why |
|---|---|---|
| Room table and unique name | Plain SQL with a unique rule on the lower-cased name, in `roombooker/db.py` | team rule: plain SQL with a constraint, no ORM; NFR6.4 |
| Browser storage of the name | The browser's local storage | BR2.6, [Q2] in the functional design; no library |
| Unique-name check | The API looks first and the database rule is the final guard | BR2.3 |

Everything else (FastAPI, `sqlite3`, httpx, pytest, ruff, React 18 with Vite in plain JavaScript, Vitest, one stylesheet, `make verify`) is as in u1-skeleton. Docker is used only for the deploy.

## Sources

- docs/technical-environment.md and team.md / project.md rules
- requirements.md (requirements-analysis): constraints, NFR4, NFR6
- `rules.md` and `functional-spec.md` of this Unit
- [Q1] in nfr-requirements-questions.md: nothing new is chosen

## Assumptions & Open Questions

None.
