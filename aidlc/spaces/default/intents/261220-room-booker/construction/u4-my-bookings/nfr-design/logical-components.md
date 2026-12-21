# Logical Components: u4-my-bookings

| Component | Role in this Unit | Where the NFR patterns apply |
|---|---|---|
| WebApp | My bookings section, ConfirmDialog, Remove button on rooms, reload after changes | NFR4.12 |
| Api | `GET /api/v1/bookings`, `DELETE /api/v1/bookings/{id}`, `DELETE /api/v1/rooms/{id}`, error mapping, the log lines | NFR2.12, NFR2.13, NFR2.14, NFR2.16, NFR1.8 |
| Store | Cancel, removal, the upcoming count, the removed-room filters, the room re-read in `create_booking`, the start-up upgrade | NFR1.7, NFR1.8, NFR1.9, NFR1.10, NFR2.15, NFR6.7 |
| Database (SQLite now) | Cascade of slots, the partial unique name index | NFR1.9, NFR6.7 |

## Failure domains

Same as u3-booking: one process, one machine, one database. Only `roombooker/db.py` touches the database.

## Sources

- `components.md` (domain-design): WebApp, Api, Store
- `tech-stack-decisions.md` of this Unit (nfr-requirements)
- `contract-summary.md` (contract-design): the routes and answers
- `functional-spec.md` of this Unit (functional-design)
- the other NFR design files of this Unit

## Assumptions & Open Questions

None.
