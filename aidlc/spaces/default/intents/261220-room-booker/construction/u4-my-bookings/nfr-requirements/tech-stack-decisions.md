# Tech Stack Decisions: u4-my-bookings

No new library. The stack is fixed by docs/technical-environment.md and the team's rules. This Unit adds only:

| Area | Choice | Why |
|---|---|---|
| Removed rooms | A removed-at column on the room table and a unique name index that covers only rooms not removed (plain SQL, in `roombooker/db.py`) | [Q1] of the functional design; team rule: plain SQL, database access only in db.py |
| Upgrade of an older database | Done by Store when the API starts, safe to repeat | BR4.11 |
| Cancel and remove writes | The same write turn and 5 second wait as booking | NFR1.8 |
| Confirmation dialog | A small React component with plain styles in `styles.css`, no UI kit | team rule: no CSS framework |
| Log lines | The standard Python `logging` module, as u3-booking | [Q1] = A |

## Sources

- docs/technical-environment.md and team.md / project.md rules
- `requirements.md` (requirements-analysis): NFR6
- `functional-spec.md` and `rules.md` of this Unit (functional-design)
- `contract-summary.md` (contract-design)
- [Q1] in nfr-requirements-questions.md

## Assumptions & Open Questions

None.
