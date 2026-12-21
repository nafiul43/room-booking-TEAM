# Performance Requirements: u1-skeleton

No inception NFR sets a speed target, so none is invented. The one number in this Unit comes from the person's answer.

| ID | Requirement | Source |
|---|---|---|
| NFR4.3 | The page shows "API not reachable" if the health request has no answer within 2 seconds. | BR1.3, [Q1] in functional-design-questions.md |
| NFR4.4 | `make verify` finishes without a manual step; no time limit is set. | NFR4 |

Throughput, latency budgets and load targets are not set. The office is one team and the health route does no database work.

## Sources

- requirements.md (requirements-analysis): NFR4
- rules.md and functional-spec.md of this Unit: BR1.3
- [Q1] in nfr-requirements-questions.md: no other speed target is set

## Assumptions & Open Questions

None.
