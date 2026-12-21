# Deployment Log

Deployed on 2026-12-20 (local time of the machine) to this laptop, the one environment, as the person asked (Q1 = A).

## Pre-deployment checks

| Check | Result |
|---|---|
| `make verify` green | Yes: 69 backend passed (1 skipped), 44 frontend passed, build done (`test-results.md`) |
| Docker and Compose installed | Docker 20.10.21, Compose 2.13.0 |
| Docker daemon running | No at first; the person started it, then it answered |
| Port 8080 free | Yes |
| Database migration | None to run by hand; the API creates its tables and upgrades an older database when it starts |
| Other containers on this machine | Two PostgreSQL containers of other projects were running; they were not touched |

## Files written in this stage

The project had no Docker files, and no earlier stage owned them. `cd-config.md` and `deployment-strategy.md` say Environment Provisioning would write them; that stage was skipped (no cloud), so they were written here instead.

- `backend/Dockerfile` and `backend/.dockerignore`: Python 3.12 image, runs as a non-root user, `DATABASE_URL=sqlite:////data/roombooker.db`, starts `uvicorn roombooker.api:app` on port 8000.
- `frontend/Dockerfile`, `frontend/nginx.conf` and `frontend/.dockerignore`: builds the page with Node 24, serves it with nginx, and passes `/api` to the API container.
- `docker-compose.yml`: services `api` (with a health check on `/api/health` and the named volume `roombooker-data` at `/data`) and `web` (port 8080), which starts after the API is healthy.

## Steps run

1. `docker compose up -d --build`: pulled the Python, Node and nginx base images, built both images, created the network and the volume, started both containers.
2. `docker compose ps`: `api` running (healthy), `web` running on `0.0.0.0:8080->80`.
3. `docker compose logs`: the API logged "Application startup complete" and two `GET /api/health` 200 answers from its own health check; nginx started its workers with no error.

The person then checked the page in a browser (see `smoke-test-results.md`).

## State now

Both containers are still running on this machine, on port 8080, with the data in the volume `roombooker-data`. Stop them with `docker compose down` (the data stays); `docker compose down -v` would also delete the data.

## Sources

- `cd-config.md` and `deployment-strategy.md` (deployment-pipeline): the stack, the steps and the smoke test
- `test-results.md` (build-test-results, from build-and-test): the green build before the deploy
- `environment-inventory.md` (environment-provisioning): not produced, since that stage was skipped
- `deployment-execution-questions.md` of this stage: Q1 = A

## Assumptions & Open Questions

- [assumption] The deploy command ran against the Docker that the person started; it was not checked which Docker context is active.
- [open] The images were built from the working copy, which is not committed to git; there is no commit id to roll back to yet (`rollback-runbook.md` assumes one).
