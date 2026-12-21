# Scalability Design: u3-booking

Nothing is designed. One API process serves one office. The database's unique pair, not process memory, guards the overlap, so a second process should also be safe; this is not tested here (see `scalability-requirements.md`).

## Sources

- `scalability-requirements.md` of this Unit (nfr-requirements)
- `functional-spec.md` of this Unit (functional-design)

## Assumptions & Open Questions

None.
