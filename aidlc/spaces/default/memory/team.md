# Team-Level Rules

> This team's affirmed practices and corrections. Loaded after `org.md` as
> strict-additive guidance.
> Populated by the practices-discovery affirmation gate. Edit at the gate,
> not directly.

## Way of Working

- **Integration branch**: main
- **Changes reach main**: by pull request
- Confirmed by the person (practices-discovery-questions.md, Q2 = A): main, by pull request with a green `make verify`; docs/technical-environment.md states no branching rule.
- Bolt worktrees follow the org.md default: trunk-based, base and merge target `main`, squash-merged per Bolt.
- CI (GitHub Actions) runs on every push, so a pull request carries a green `make verify` before merge.

## Walking Skeleton

- The first slice is a walking skeleton: `GET /api/health` returning `{"status": "ok"}`, plus a page badge reading "API connected" when that route answers (stated in docs/technical-environment.md, Rules).
- The skeleton runs through backend (FastAPI), the Vite dev proxy for `/api`, and the React page, and is verified with `make verify`.

## Testing Posture

- **Methodology**: tdd
- **Ordering**: Write a failing test for each behaviour first, then the code that makes it pass, and never change an existing assertion to make a test pass.
- **Methodology evidence**: docs/technical-environment.md, Rules: "Write the test first for every behaviour. Never change an existing assertion to make a test pass."
- Backend tests use pytest (with httpx); frontend tests use Vitest and Testing Library.
- Lint with ruff for the backend.
- `make verify` is the single check: ruff, backend tests, frontend tests, and the frontend build.
- The no-overlap booking rule needs a test that proves the database rejects an overlapping insert, not only a Python pre-check.
- The org.md workshop-scope default adds no extra new-test floor; the existing suite must stay green.

## Guard Policy

<!-- Affirmed by the team. Mode: strict, relaxed, or off. Strict here holds for every intent, whatever one person asks in chat; relaxed or off here applies to every intent whose policy came from its scope, unless project.md or the person sets another; changing this line changes it. A section under the retired Change Control heading, written by an earlier release, is still read. -->

## Deployment

- Operation phase only: Docker Compose on the team's mob laptop running PostgreSQL, the API, and nginx serving the frontend on port 8080. No cloud account.
- `DATABASE_URL` selects SQLite (development) or PostgreSQL (deploy).
- CI: GitHub Actions runs `make verify` and builds both images on every push.
- This overrides the org.md default of deploy-on-merge to a staging environment with a manual production gate; the documents name no staging or production tiers.
- Docker is used only for the deploy, never for local development.
- Rollback: not stated in the documents; to be defined in the Operation phase.

## Code Style

- Backend: Python 3.12 or later, linted with ruff. The `roombooker/db.py` module is the only one that talks to the database.
- Frontend: React 18 with Vite, plain JavaScript, all styles in `src/styles.css`.
- Every API route starts with `/api`; errors are JSON `{"detail": "<message>"}`.
- Times are local office time, ISO 8601 strings without a time zone.
- Naming follows language idioms (snake_case for Python, camelCase for JavaScript); no formatter is named beyond ruff.
## Forbidden

<!-- Team-specific forbidden patterns -->

## Mandated

<!-- Team-specific mandates -->

## Corrections

<!-- Self-learning loop appends here. -->
