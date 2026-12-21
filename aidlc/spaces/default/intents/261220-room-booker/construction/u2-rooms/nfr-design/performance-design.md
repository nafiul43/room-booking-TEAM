# Performance Design: u2-rooms

No speed target is set, so there is no caching, pooling or async design.

| Requirement | Design |
|---|---|
| NFR4.4 | `make verify` (ruff, backend tests, frontend tests, frontend build) stays the one automatic check and runs the new tests with no manual step. |

The room list is a single query in name order; the unique index on the lower-cased name also serves the duplicate check, so no extra index is added.

## Sources

- `performance-requirements.md` of this Unit: no target, NFR4.4
- `scalability-requirements.md`, `reliability-requirements.md`, `security-requirements.md` and `observability-requirements.md` of this Unit (the other NFR design files answer them)
- `tech-stack-decisions.md` of this Unit: plain SQL, no new tool
- `functional-spec.md` of this Unit: add and list workflows
- `contract-summary.md` (contract-design): `/api/v1/rooms`

## Assumptions & Open Questions

None.
