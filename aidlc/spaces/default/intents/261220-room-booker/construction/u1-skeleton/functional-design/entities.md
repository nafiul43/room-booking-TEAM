# Entities: u1-skeleton

This Unit stores nothing. The walking skeleton proves the page, the API and the database module are wired together, and the Room and Booking entities arrive in later Units (U2 and U3, owned by Store). The one value that crosses the boundary is the health answer.

```yaml
entities: []
values:
  - name: HealthAnswer
    description: The body returned by GET /api/health.
    attributes:
      - name: status
        logical_type: text
        required: true
        allowed_values: ["ok"]
  - name: BadgeState
    description: What the API badge on the page shows. Held in the page only, never stored.
    attributes:
      - name: state
        logical_type: text
        required: true
        allowed_values: ["checking", "connected", "not-reachable"]
        default: "checking"
```

## Summary

No entities. Two small values: `HealthAnswer` (from the API) and `BadgeState` (in the page). Store owns no tables yet; its connection is chosen by `DATABASE_URL`, SQLite when it is not set [NFR6].

## Sources

- components.md (domain-design): Store owns Room and Booking, which arrive in U2 and U3
- contract-summary.md (contract-design): `GET /api/health`
- [Q1] and [Q2] answers in functional-design-questions.md

## Assumptions & Open Questions

None.
