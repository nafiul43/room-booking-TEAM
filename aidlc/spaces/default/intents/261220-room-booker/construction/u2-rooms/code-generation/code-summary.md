# Code Summary: u2-rooms

## Files created or changed

- Backend: `backend/roombooker/db.py` (`init_db`, `create_room`, `room_name_taken`, `list_rooms`, `DuplicateRoomName`, one shared fold expression for the unique index, the look-first check and the list order) and `backend/roombooker/api.py` (`POST` and `GET /api/v1/rooms`, `check_room`, `read_user`, start-up hook). Tests: `test_rooms_db.py`, `test_rooms_api.py`.
- Frontend: `api.js` (request helper with `X-User`), `nameStore.js`, `NameField.jsx`, `RoomList.jsx`, `RoomForm.jsx`, `RoomsSection.jsx`, changes to `App.jsx` and `styles.css`, and tests `api.test.js`, `NameField.test.jsx`, `RoomList.test.jsx`, `RoomForm.test.jsx`, `RoomsSection.test.jsx`.
- The u1-skeleton tests were not changed; none needed an edit.

## Key decisions

- The `room` table (id, name, capacity) and one unique index on the A-to-Z-folded name are created when the API starts, only if missing. Nothing else was added to the data model.
- Capacity is a JSON integer from 1 to 2147483647; refusals are 400 with the messages in `rules.md`. The capacity message reads "Capacity must be a whole number from 1 to 2147483647." (the NFR design wording); `rules.md` BR2.2 still carries the older sentence.
- The API looks first and answers 409 for a taken name; the database index is the final guard, and two simultaneous creates save one room.
- `X-User` is percent-encoded by the page and decoded by `read_user`; a broken value is treated as no name.
- The name lives in the browser's local storage; `fireEvent` is used in tests (no new test dependency).

## Test coverage

Backend 13 new tests (Store 5, Api 8); frontend 13 new tests. `make verify` passes: ruff clean, 22 backend and 20 frontend tests green, frontend build done. No coverage floor applies in this scope.

## Written but not run

- Plan Step 8, second box: the live add and list of a room through the Vite proxy was not done. The developer started both servers (the API created its database file at start-up), but the request through port 5173 was blocked by the auto-mode check and was not retried another way. The same routes are covered by the Api tests against real SQLite; the proxy path itself was not exercised in this Unit (it was in u1-skeleton for the health route). The box is left unticked.
- PostgreSQL: not built or tested, as the plan says (open item carried from the NFR requirements).

## Deviations from the plan

- One more Api test (8, not 7) and one more RoomList test than planned.
- The table is created in a start-up hook, so a bare `TestClient(app)` without `with` does not create it; the room tests use the hook.
- `room_name_taken` is a Store function the plan implied without naming.

## Sources

- `code-generation-plan.md` and `unit-test-instructions.md` of this Unit
- `functional-spec.md`, `rules.md`, `entities.md`, `performance-design.md`, `security-design.md`, `contract-summary.md`, `unit-of-work.md` and `requirements.md` (the inputs this Unit consumed)

## Assumptions & Open Questions

- [open] The PostgreSQL run of the `room` table and index is not in any planned check.
- [open] `rules.md` BR2.2 wording of the capacity message differs from the built message.
