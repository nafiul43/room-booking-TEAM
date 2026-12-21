# Tech Stack Decisions: u1-skeleton

No new choice is made here. The stack is fixed by docs/technical-environment.md and the team's rules; this file records it for the Unit.

| Area | Choice | Why |
|---|---|---|
| Backend | Python 3.12 or later, FastAPI, standard-library `sqlite3` | stated stack; NFR6 |
| HTTP client in tests | httpx | the team uses httpx and never `requests` |
| Backend tests and lint | pytest, ruff | NFR4 |
| Frontend | React 18 with Vite, plain JavaScript, Node.js 24 | stated stack; no TypeScript |
| Frontend tests | Vitest with Testing Library | NFR4 |
| Styles | one file, `src/styles.css`, no CSS framework or UI kit | team rules |
| Database | SQLite by default, chosen by `DATABASE_URL` | NFR6 |
| Dev proxy | Vite proxies `/api` to the backend | walking-skeleton rule |
| Check command | `make verify` (ruff, backend tests, frontend tests, frontend build) | NFR4 |

Docker is used only for the deploy (Operation), never for local work.

## Sources

- docs/technical-environment.md and team.md / project.md rules
- requirements.md (requirements-analysis): constraints, NFR4, NFR6
- summary confirmed in nfr-requirements-questions.md: nothing new is chosen

## Assumptions & Open Questions

None.
