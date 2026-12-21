# Health Check Report

| Component | Check | Result |
|---|---|---|
| `api` container | Compose health check, `GET /api/health` every 5 seconds | healthy; 200 answers in the log |
| `api` start-up | Log | "Application startup complete": tables created or upgraded without error |
| `web` container | `docker compose ps` | running, port 8080 mapped to nginx on port 80 |
| `web` start-up | Log | nginx workers started, no error |
| Data volume | `roombooker-data` mounted at `/data` | present; the SQLite file lives there |

## What this does not prove

- `GET /api/health` does no database work (NFR6.2), so it does not prove the database file is usable. The API's start-up finishing, and the person's Rooms list loading (a database read), do.
- Nothing was written to the database during the deploy check, so a write was not exercised on the deployed stack.
- Resource use, logs over time and restarts were not watched.

## Sources

- `cd-config.md` and `deployment-strategy.md` (deployment-pipeline): the health check and the smoke test
- `test-results.md` (build-and-test): the NFR6.2 and NFR4.7 results
- `environment-inventory.md` (environment-provisioning): not produced, since that stage was skipped

## Assumptions & Open Questions

- [open] Observability Setup, the next stage, decides what is watched after the deploy.
