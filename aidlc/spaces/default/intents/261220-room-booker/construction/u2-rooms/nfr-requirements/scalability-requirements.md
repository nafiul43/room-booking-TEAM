# Scalability Requirements: u2-rooms

| ID | Requirement | Source |
|---|---|---|
| NFR4.10 | The room list is returned whole in one answer, with no paging, because an office has a short list of rooms; no room count is promised beyond that. A test with 25 rooms expects all 25 in one answer. | BR2.5 |

No load target, growth figure or scaling behaviour is required.

## Sources

- requirements.md (requirements-analysis): intent analysis (one office), NFR4
- `rules.md` and `functional-spec.md` of this Unit: BR2.5
- contract-summary.md (contract-design): `GET /api/v1/rooms` answers a plain list

## Assumptions & Open Questions

None.
