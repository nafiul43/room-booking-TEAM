# Observability Design: u3-booking

| Requirement | Design |
|---|---|
| NFR2.11 | When the Api answers 503 busy it writes one log line with the room id, through the logger u1-skeleton already uses for unexpected errors. A test checks the line is written. |

Nothing else is designed beyond u1-skeleton's fixed 500 sentence and server log.

## Sources

- `observability-requirements.md` of this Unit (nfr-requirements)
- [Q1] in nfr-design-questions.md

## Assumptions & Open Questions

None.
