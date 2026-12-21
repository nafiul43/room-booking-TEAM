# Practices Discovery Questions

## Q1. What your documents already answer

Your technical-environment notes (docs/technical-environment.md) already settle these, so they are confirmed together:

- Write a failing test first for every behaviour, and never change an existing assertion to make a test pass (test-driven development), from "Rules".
- Build a thin end-to-end slice first: a walking skeleton, which is a minimal version that runs the whole way through to prove the pieces connect before the real features go in. Yours is `GET /api/health` plus an "API connected" badge on the page, from "Rules".
- `make verify` (ruff, backend tests, frontend tests, frontend build) is the one check for everything, from "Commands".
- Deploy with Docker Compose on the team's mob laptop (PostgreSQL, the API and nginx on port 8080), and run `make verify` plus both image builds in GitHub Actions on every push, from "Deployment".
- Code style: Python 3.12+ linted with ruff, plain JavaScript React with all styles in `src/styles.css`, every route under `/api`, errors as `{"detail": "<message>"}`, from "Rules" and "Stack".
- Never use `requests`, an ORM for the booking rule, a CSS framework, TypeScript, or Docker for local development, from "Prohibited".

A. All correct
B. Some need changing (say which and how)
X. Other (please specify)

[Answer]: A

## Q2. [Delivery] Which branch do changes land on, and how do they get there?

Your documents do not say. Suggested default: everyone's work merges into `main`, and each change reaches `main` through a pull request that has a green `make verify`.

A. `main`, by pull request (suggested)
B. `main`, by pushing directly
C. A different branch (say which, and whether by pull request or direct push)
X. Other (please specify)

[Answer]: A

## Consolidated Summary Confirmation

Does this all look correct before I generate the artifact?

- Looks correct
- Request changes

[Answer]: Looks correct
