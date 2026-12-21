# Deployment Execution Questions

Source: `cd-config.md` and `deployment-strategy.md` (deployment-pipeline). Environment Provisioning was skipped (no cloud), so there is no environment inventory. Pre-deployment checks done here: `make verify` is green; Docker 20.10.21 and Docker Compose 2.13.0 are installed, but the Docker daemon is not running on this machine (`docker ps` cannot connect). No Dockerfile or Compose file exists in the project, and no earlier stage writes them: Environment Provisioning does not author files, and Code Generation never planned them.

Not asked, because the documents settle them: the target is the mob laptop on port 8080, the first deploy uses SQLite in a named volume, no database migration beyond the start-up upgrade the API already runs, and the deployment window is whenever the team runs it.

## Q1. [Trade] How far should this stage go with the deploy?

Why it matters: a deploy needs the files that describe the images and the Compose stack, and a running Docker. Writing the files is new work in the project folder. Running them builds two images and starts two containers on port 8080 of this machine.

A. Write the Docker files (an API image, an nginx image that serves the built page and passes `/api` through, and a Compose file with the SQLite volume), then run the deploy and the smoke test here. You start Docker first and tell me; if it is not running I stop and say so. Gives a real, checked deploy.
B. Write the Docker files and the run steps, but do not run anything. The team runs `docker compose up -d --build` on the mob laptop. The smoke test results stay unrun and the stage says so.
X. Other (please specify)

[Answer]: A

## Sources

- `cd-config.md` and `deployment-strategy.md` (deployment-pipeline): the target, the stack and the smoke test
- `test-results.md` (build-and-test): the green build this deploy starts from
- `environment-inventory.md` (environment-provisioning): not produced, since that stage was skipped for lack of any cloud environment
- `docs/technical-environment.md`: Docker Compose on the mob laptop, nginx on port 8080

## Assumptions & Open Questions

- [assumption] Port 8080 is free on the machine that runs the deploy.
- [open] Docker is not running here, so nothing has been built or started.

## Consolidated Summary Confirmation

- Looks correct
- Request changes

[Answer]: Looks correct
