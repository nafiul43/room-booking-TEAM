# Logical Components: u1-skeleton

| Component | Role in this Unit | Where the NFR patterns apply |
|---|---|---|
| WebApp | Page shell, API badge with a 2 second limit, shared error display | NFR4.3, NFR4.5, NFR4.6 |
| Api | `GET /api/health`, error handlers, `/api` prefix | NFR2.1 to NFR2.4, NFR4.7 |
| Store | Database connection chosen by `DATABASE_URL`; no tables yet | NFR6.1, NFR6.2, NFR6.3 |
| Database (SQLite or PostgreSQL) | External dependency of Store | NFR6.3 |

## Failure domains

WebApp, Api and Store run in one process on one machine (the page is served by the Vite dev server in development and by nginx in the deploy), so the failure domain is the whole app. If the API is down the page still loads and says so. There is no shared resource other than the database file or server, and no blast radius beyond the app itself.

## Isolation

The page reaches the database only through Api, and Api only through Store, as the component catalogue requires; `roombooker/db.py` is the only module that touches the database.

## Sources

- components.md (domain-design): WebApp, Api, Store
- the other NFR design files of this Unit

## Assumptions & Open Questions

None.
