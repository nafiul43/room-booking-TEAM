# Observability Design: u4-my-bookings

| Requirement | Design |
|---|---|
| NFR2.16 | After a cancel commits, Api writes one `INFO` line with the booking id and the time. After a room removal commits, one `INFO` line with the room id, the time and the count of cancelled bookings. No name is ever logged. A busy 503 on either route logs the room id (removal) or booking id (cancel), the same way booking logs the room id (NFR2.11 of u3-booking). |

## Sources

- `observability-requirements.md` of this Unit (nfr-requirements)
- `rules.md` of this Unit (functional-design): BR4.5, BR4.6
- `observability-design.md` of u3-booking is the pattern

## Assumptions & Open Questions

None.
