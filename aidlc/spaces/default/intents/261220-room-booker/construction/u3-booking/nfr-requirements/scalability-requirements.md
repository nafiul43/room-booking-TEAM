# Scalability Requirements: u3-booking

Not required. One office, one API process, a small number of rooms. The half-hour slot design (BR3.8) keeps one row per held half-hour, which is small for this use.

## Sources

- requirements.md (requirements-analysis): NFR1
- `rules.md` of this Unit (functional-design): BR3.8

## Assumptions & Open Questions

- [assumption] One API process; the database's own unique rule, not process memory, guards the overlap, so a second process should also be safe; this is not tested here.
