# Performance Design: u1-skeleton

No speed target is set (nfr-requirements Q1 = A), so there is no caching, pooling or async design. The design has one budget.

| Requirement | Design |
|---|---|
| NFR4.3 | The page sets a 2 second limit on its single health request (an abort after 2 seconds) and then shows "API not reachable". |
| NFR4.4 | `make verify` runs ruff, the backend tests, the frontend tests and the frontend build in one go with no manual step. |

The health route does no database work, so its cost is the cost of one small JSON answer.

## Sources

- performance-requirements.md of this Unit; rules.md BR1.3
- `functional-spec.md` of this Unit: the badge workflow and its 2 second limit
- `tech-stack-decisions.md` of this Unit: the stack and `make verify` that the budget relies on
- [Q1] in nfr-design-questions.md: summary confirmed

## Assumptions & Open Questions

None.
