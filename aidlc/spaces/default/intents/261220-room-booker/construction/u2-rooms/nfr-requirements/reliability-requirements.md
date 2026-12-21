# Reliability Requirements: u2-rooms

No availability target is set. What matters is that room data stays correct and the page tells the truth when something fails.

| ID | Requirement | Source |
|---|---|---|
| NFR6.4 | The database itself rejects a second room whose name differs from an existing room only by capital letters A to Z (other letters are compared as typed, BR2.3), so two requests for one new name at once save one room and answer the other 409. A test inserts "Orchid" and "orchid" straight into the database and expects the second to fail. | BR2.3, FR1.1, team rule: constraints in the database |
| NFR6.5 | The SQL that creates and reads the Room table is plain SQL that SQLite runs now and PostgreSQL must run in the deploy. It is tested on SQLite in this Unit. Running the Room table and its unique index on PostgreSQL is NOT yet in any planned check: Bolt 3's PostgreSQL check in the delivery plan covers only the booking overlap rule. It is carried as an open item below. | NFR6 |
| NFR4.8 | The Rooms section shows its loading, empty and error states, and a refused or failed add keeps what the person typed. A frontend test covers each state. | BR2.5, BR2.8 |

Backup, recovery and fault tolerance beyond the above: not required.

## Sources

- requirements.md (requirements-analysis): NFR6, FR1.1
- `rules.md` and `functional-spec.md` of this Unit: BR2.3, BR2.5, BR2.8
- contract-summary.md (contract-design)
- bolt-plan.md (delivery-planning): PostgreSQL check in Bolt 3

## Assumptions & Open Questions

- [open] The PostgreSQL run of the Room table and its lower-cased unique index has no home in the delivery plan. The person should decide, at the u3-booking Bolt, to include it in the PostgreSQL check; until then NFR6 is verified on SQLite only for rooms.
