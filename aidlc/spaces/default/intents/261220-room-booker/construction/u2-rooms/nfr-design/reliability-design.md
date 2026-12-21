# Reliability Design: u2-rooms

| Requirement | Design |
|---|---|
| NFR6.4 | The Room table is created with a unique index on the lower-cased name (`lower(name)`), so the database rejects a name that differs only by capital letters. Because names are saved trimmed (BR2.4), the index needs no trim. The Api looks for the name first and answers 409 with a clear sentence; when the database rule rejects an insert that slipped past the look (two requests at once), Store reports it as a duplicate-name error and the Api answers the same 409. |
| NFR6.4 (same letters everywhere) | To keep both engines folding the same letters (A to Z only, as BR2.3 says), the index, the look-first check and the list order all use one expression: the name with A to Z folded to lower case by an explicit translate of those 26 letters, not the engine's own `lower()`. Store holds that expression in one place. |
| NFR6.5 | The table and index are written in SQL that SQLite and PostgreSQL both accept (`CREATE TABLE IF NOT EXISTS`, text and integer columns, a generated integer key declared per engine inside `db.py`, the new id read back per engine, and the duplicate error mapped per engine to the one duplicate-name error, `CREATE UNIQUE INDEX IF NOT EXISTS ... ON room (lower(name))`). The pattern follows the team rule: plain SQL, access only in `roombooker/db.py`. This Unit tests it on SQLite; the PostgreSQL run is the open item recorded in the requirements. |
| Table creation | Store creates the table and index when the API starts, only if missing (Q1 = A), so a fresh checkout works with no setup (NFR6.3) and a restart keeps the data. One API process is assumed (the deploy runs one), so no two processes create the table at once. |
| NFR4.8 | The Rooms section keeps one state at a time (loading, empty, error, populated) and the add form keeps its typed values after a refusal or a failed request; a frontend test covers each state. |

No retry, queue or backup is designed: one process, one database, no outside calls.

## Sources

- `reliability-requirements.md` of this Unit; `rules.md` BR2.3, BR2.4, BR2.8; `entities.md`
- [Q1] in nfr-design-questions.md

## Assumptions & Open Questions

- [open] The PostgreSQL run of the Room table and its unique index is not yet in any planned check (see the reliability requirements of this Unit); until it is added, this design is verified on SQLite only.
