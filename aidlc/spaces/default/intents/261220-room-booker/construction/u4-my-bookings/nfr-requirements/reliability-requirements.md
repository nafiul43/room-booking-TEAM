# Reliability Requirements: u4-my-bookings

| ID | Requirement | Source |
|---|---|---|
| NFR4.12 | The page shows every state of My bookings and of the two dialogs: no name, loading, empty (not an error), list, and a refusal's `detail` or "API not reachable". A refused cancel or remove keeps the item in the list. Tests cover each state. | NFR4, BR4.9, BR4.10 |
| NFR6.7 | A database made by an earlier version is upgraded in place when the API starts: the removed-at column is added, the room name unique index is replaced by one for rooms not removed, and no room or booking changes. Running the start-up twice changes nothing more. A test starts from an older database and checks all three. | NFR6, BR4.11 |
| NFR1.10 | A booking made at the same moment as a room removal never lands on the removed room: the booking re-reads the room inside its write turn. A test removes a room and then books it, and expects 404. | BR4.7 |

## Open items

- [open] The PostgreSQL proof of Bolt 3 is still unmet and the Store still runs on SQLite only; the upgrade in NFR6.7 is SQLite only too. No Unit owns PostgreSQL support; the person decides (Build and Test or Operation).

## Sources

- `requirements.md` (requirements-analysis): NFR4, NFR6
- `rules.md` of this Unit (functional-design): BR4.7, BR4.9 to BR4.11
- [Q1] in nfr-requirements-questions.md

## Assumptions & Open Questions

- [open] See the open item above: PostgreSQL support has no owner.
