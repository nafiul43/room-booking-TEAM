# Observability Requirements: u4-my-bookings

Beyond what u1-skeleton and u3-booking set (unexpected errors answer the fixed 500 sentence and are logged; a busy answer is logged).

| ID | Requirement | Source |
|---|---|---|
| NFR2.16 | Each cancelled booking and each removed room writes one log line with the id and the time, and never a person's name. For a room removal the line also gives how many bookings were cancelled. A test checks the line and that it holds no name. A busy 503 is logged like booking's (NFR2.11). | [Q1] = A, BR4.5, BR4.6 |

## Sources

- `requirements.md` (requirements-analysis): NFR2
- `rules.md` of this Unit (functional-design): BR4.5, BR4.6
- [Q1] in nfr-requirements-questions.md

## Assumptions & Open Questions

None.
