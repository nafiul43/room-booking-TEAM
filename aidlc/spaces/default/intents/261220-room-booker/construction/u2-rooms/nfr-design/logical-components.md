# Logical Components: u2-rooms

| Component | Role in this Unit | Where the NFR patterns apply |
|---|---|---|
| WebApp | Rooms section (list and add form), NameField kept in browser storage and sent as `X-User` | NFR4.8 |
| Api | `POST` and `GET /api/v1/rooms`, input checks, the `X-User` reader, 409 mapping | NFR2.5, NFR2.7, NFR4.10 |
| Store | Room table and lower-cased unique name index created at start; insert, list, duplicate-name error | NFR2.6, NFR6.4, NFR6.5 |
| Database (SQLite now, PostgreSQL in the deploy) | Enforces the unique name | NFR6.4, NFR6.5 |

## Failure domains

Same as u1-skeleton: one process, one machine, one database; no shared resource and no blast radius beyond the app. The page and Api reach the database only through Store, and only `roombooker/db.py` touches it.

## Sources

- components.md (domain-design): WebApp, Api, Store
- the other NFR design files of this Unit

## Assumptions & Open Questions

None.
