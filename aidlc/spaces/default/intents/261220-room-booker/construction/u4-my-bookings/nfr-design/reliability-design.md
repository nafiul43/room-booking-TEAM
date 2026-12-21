# Reliability Design: u4-my-bookings

| Requirement | Design |
|---|---|
| NFR4.12 | A new My bookings section keeps one state: no name, loading, empty, list or error text. A refused cancel or remove leaves the list as it was and shows the `detail` (or "API not reachable"). A small ConfirmDialog is shared by Cancel and Remove: it moves focus in, returns it on close, and closes on Escape or Keep. The list reloads after any booking, cancel or removal, and when the name changes. |
| NFR6.7 | `start_store()` runs the upgrade in one write turn: add the `removed_at` column when `PRAGMA table_info` does not list it, read the room name index from `sqlite_master`, and when it is the old kind drop it and create the partial unique index on the folded name where `removed_at IS NULL`. When it is already the new kind nothing happens, so a second start changes nothing (answer to Q1 = A). A crash mid-way rolls back and leaves the old index. |
| NFR1.10 | `create_booking` re-reads the room inside its write turn and raises "room not found" for a missing or removed room, so a removal committed first wins. Room removal takes the same write turn, so the two never overlap. A test removes a room and then books it, and expects 404. |

SQLite only: the upgrade and the cascade rely on SQLite catalogue reads. PostgreSQL support still has no owner (open item carried from functional design).

## Sources

- `reliability-requirements.md` of this Unit (nfr-requirements)
- `rules.md` and `functional-spec.md` of this Unit (functional-design): BR4.7, BR4.9 to BR4.11
- [Q1] in `nfr-design-questions.md`

## Assumptions & Open Questions

- [open] PostgreSQL support has no owner; the person decides (Build and Test or Operation).
