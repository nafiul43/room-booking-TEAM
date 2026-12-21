# External Dependency Map

A Bolt is one build pass over a piece of the work, ending in something that runs. Nothing outside this team holds any Bolt up: there are no outside APIs, no data to wait for, no approvals and no hand-offs from another team. Building is fully contained.

| Item | Needed by Bolt | Owner | Lead time | If it slips |
|---|---|---|---|---|
| none | none | none | none | not applicable |

Tools the build needs on the machine (Python 3.12 or later, Node 24, and for the PostgreSQL check in Bolt 3 a way to run PostgreSQL) are setup prerequisites, not outside dependencies. Docker is used only for the deploy in Operation, never for local development, so the PostgreSQL check in Bolt 3 needs a PostgreSQL available another way. How that is arranged is settled in Functional Design.

## Sources

- team-practices.md (practices-discovery): tools, Docker only for the deploy
- bolt-plan.md in this stage

## Assumptions & Open Questions

- [assumption] A PostgreSQL instance for the Bolt 3 check can be provided without Docker on the build machine. If not, the PostgreSQL check moves to the Operation phase and the plan says so then.
