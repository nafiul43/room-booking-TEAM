# CD Configuration

## Summary

There is one environment, the team's mob laptop, and one deploy path: a person runs Docker Compose by hand from an up-to-date `main` once CI is green. There is no automatic deploy, no staging or production tier, no registry and no feature flag service. The Compose and Docker files do not exist yet; Environment Provisioning writes them, and this document says what they must do.

## Environment promotion

| Step | Rule |
|---|---|
| Before a deploy | The `verify` CI job (`ci-config.md`, `quality-gates.md`) is green on the commit being deployed, and the working copy is that commit on `main` |
| Who deploys | A person on the team at the laptop; running the command is the approval |
| Environments | One: the mob laptop. No promotion between tiers |
| Command | `docker compose up -d --build` from the project root (names and files set by Environment Provisioning) |

## Stack the Compose file must run (Q1 = A)

- The API and nginx serving the built frontend on port 8080, with `/api` passed through to the API.
- The API uses SQLite: `DATABASE_URL` points at a file inside a named volume, so the data survives a restart or a rebuild.
- No PostgreSQL service in this first deploy. The document names one; the person chose SQLite for now because the API has no PostgreSQL support. Adding it later means building that support first.
- No password, key or connection string is written into an image or a committed file.

## Health check and smoke test

After a deploy, `GET http://localhost:8080/api/health` must answer `{"status": "ok"}`, and the page at `http://localhost:8080/` must show "API connected". `GET /api/health` is the single health check (NFR4.7) and does no database work (NFR6.2), so it does not prove the database file is usable; the smoke test therefore also opens the Rooms list on the page and expects a table or the empty message, not an error.

## Not in scope

Feature flags, canary or blue-green traffic shifting, an image registry, automated deploys and cloud resources: none are used here.

## Sources

- `ci-config.md` and `quality-gates.md` (ci-pipeline): the CI gate that must be green before a deploy
- `infrastructure-specification.md` and `cicd-pipeline.md` (infrastructure-design): not produced, since Infrastructure Design was skipped for every Unit, so this document rests on the documents below
- `docs/technical-environment.md`: the Deployment section
- `deployment-pipeline-questions.md` of this stage: Q1 = A

## Assumptions & Open Questions

- [assumption] Port 8080 on the laptop is free and nginx can reach the API by its Compose service name.
- [accepted] The first deploy departs from the document's PostgreSQL service; the no-overlap rule stays unproven on PostgreSQL.
- [open] The Compose and Docker files do not exist yet.
