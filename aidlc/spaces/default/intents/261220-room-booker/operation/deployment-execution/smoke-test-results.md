# Smoke Test Results

| Check | Who ran it | Result |
|---|---|---|
| API health through its own container check (`GET /api/health` inside the API container) | Docker, read from `docker compose logs` | Pass: two 200 answers; the container reports healthy |
| The page at `http://localhost:8080` shows "API connected" | The person, in a browser | Pass (reported by the person) |
| The Rooms list loads (a table or the empty message, no error) | The person, in a browser | Pass (reported by the person) |
| `GET /api/health` through nginx on port 8080 | Not run by me | Covered only indirectly: the page's badge asks for it through nginx, so the person's check passing shows the path works |

I sent no request to port 8080 myself: `curl` is denied in this project's settings and I did not use another tool to do the same thing.

## Not tested

- A booking, a cancel and a room removal on the deployed stack. They are covered by the unit tests, not by this smoke test.
- The rollback runbook has not been run.

## Sources

- `cd-config.md` (deployment-pipeline): the smoke test definition
- `deployment-strategy.md` (deployment-pipeline): the steps and the Operation rule on smoke tests
- `test-results.md` (build-and-test): the build the deploy started from
- `environment-inventory.md` (environment-provisioning): not produced, since that stage was skipped

## Assumptions & Open Questions

- [assumption] The person's "Works" means both the badge and the Rooms list, as the question asked.
- [open] A fuller check (add a room, book it, see it in My bookings, cancel) was not done on the deployed stack.
