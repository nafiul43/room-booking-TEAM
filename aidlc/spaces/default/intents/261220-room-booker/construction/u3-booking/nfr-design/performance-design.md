# Performance Design: u3-booking

| Requirement | Design |
|---|---|
| NFR1.6 | A booking is within one business day, on the hour or half hour (BR3.4, BR3.5), so it makes at most 20 slot rows. Store inserts them in a single transaction with plain statements; no batching, cache or index beyond the unique pair is designed. The BR3.4 and BR3.5 tests cover the bounds. |

No response-time or load target exists, so none is designed.

## Sources

- `performance-requirements.md` of this Unit (nfr-requirements); `rules.md` BR3.4, BR3.5
- `functional-spec.md` of this Unit (functional-design)

## Assumptions & Open Questions

None.
