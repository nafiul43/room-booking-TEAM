# Deployment Pipeline Questions

Source: `docs/technical-environment.md` (Deployment: Docker Compose on the team's mob laptop with PostgreSQL, the API and nginx on port 8080, no cloud account), `team.md` (Deployment: rollback is left for this phase), `ci-config.md` and `quality-gates.md` (ci-pipeline), and the PostgreSQL gap from Build and Test.

Settled by those documents and not asked: one environment (the mob laptop), no staging or production tiers, no cloud, no feature flag service, deploys by hand from `main` after CI is green, and a recreate-style deploy (stop the containers, start the new ones), since one laptop has no second copy to switch to. Infrastructure Design was skipped for every Unit, so there is no infrastructure specification to read; this stage designs only against the documents above.

## Q1. [Trade] Which database does the first Compose deploy use?

Why it matters: the API can only talk to SQLite today. `db.py` has no PostgreSQL connection, no PostgreSQL parameter style and no PostgreSQL schema, and u4's start-up upgrade is SQLite only. The documents say the deploy runs PostgreSQL, so the two do not match yet.

A. Run the API on SQLite inside Compose, with the database file in a named volume that survives restarts. The PostgreSQL service is left out for now. Small and working, but it departs from the document and the no-overlap rule still is not proven on PostgreSQL.
B. Keep PostgreSQL as the document says. First add PostgreSQL support to the Store as an extra piece of build work (connection, parameters, schema, the upgrade, and the PostgreSQL overlap test running against a real PostgreSQL), then deploy. Matches the document and closes the gap, but is a new Unit's worth of work before anything deploys.
X. Other (please specify)

[Answer]: A

## Q2. [Design] How does a rollback work?

Why it matters: `team.md` says the rollback is not stated in the documents and must be defined here, and the operation rules require rollback steps for every deployment.

A. Before each deploy, tag the running images as `previous` and copy the database volume to a dated backup. To roll back, start the `previous` images with the same Compose file; restore the backup only if the new version changed the data. Simple and works on one laptop.
B. Redeploy the last good commit by checking it out and rebuilding the images. No saved images or backups to keep, but slower, and the data is not protected.
X. Other (please specify)

[Answer]: B

## Sources

- `docs/technical-environment.md`: the Deployment section
- `ci-config.md` and `quality-gates.md` (ci-pipeline): what CI runs and gates, and the accepted PostgreSQL gap
- `build-and-test-summary.md` (build-and-test): AC2.2.4 unproven on PostgreSQL, and no PostgreSQL support in the Store
- `team.md` (practices-discovery): rollback to be defined in Operation

## Assumptions & Open Questions

- [assumption] One environment only, so there are no promotion gates beyond CI green on `main`.
- [assumption] The person at the laptop approves each deploy by running it; no automatic production deploy.
- [open] The Compose and Docker files do not exist yet; Environment Provisioning writes them.

## Consolidated Summary Confirmation

- Looks correct
- Request changes

[Answer]: Looks correct
