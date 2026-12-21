# Rules: u2-rooms

```yaml
rules:
  - id: BR2.1
    statement: A room must have a name; a blank name, or one that is only spaces, is refused.
    category: validation
    applies_to: Room.name, POST /api/v1/rooms
    trigger: a request to create a room
    logic: IF the name with spaces at the start and end removed is empty THEN refuse with 400 and a detail that names the name field ("Room name is required.").
    violation: 400 {"detail": "Room name is required."}; no room is saved; the page keeps what was typed.
    source: AC1.1.3
  - id: BR2.2
    statement: A room's capacity must be a whole number of at least 1.
    category: validation
    applies_to: Room.capacity, POST /api/v1/rooms
    trigger: a request to create a room
    logic: A whole number is a JSON integer (8, not 8.5, "8", true or null). IF the capacity is missing, is not a whole number, or is less than 1 (a very large number is accepted if the database can hold it, otherwise refused the same way) THEN refuse with 400 and a detail that names the capacity field ("Capacity must be a whole number of at least 1.").
    violation: 400 {"detail": "Capacity must be a whole number of at least 1."}; no room is saved; the page keeps what was typed.
    source: AC1.1.3
  - id: BR2.3
    statement: Two existing rooms never have the same name, ignoring capital letters and spaces at the start and end. The database enforces it; the API checks first to give a clear message.
    category: constraint
    applies_to: Room.name, Store, POST /api/v1/rooms
    trigger: a request to create a room whose valid name matches an existing room's name
    logic: IF a room that exists now has the same name ignoring capitals and edge spaces THEN refuse with 409 and a detail that says the name is taken. The API looks first; the Store's unique rule is the final guard, so two requests for the same new name at once save one and answer the other 409.
    database_guarantee: Store creates the Room table with a unique rule on the lower-cased name that holds for rooms that exist now (a unique index on lower(name) in SQLite and in PostgreSQL), so the database itself rejects a name that differs only by capitals, whatever the API checked. Because the rule counts only rooms that exist now, U4 removes a room by deleting its row (history then keeps the room's name itself, decided in U4); if U4 chooses to mark rooms instead, it must change this rule to a partial unique index on live rooms in the same Unit. A test inserts "Orchid" and "orchid" straight into the database and expects the second to fail.
    scope_note: "Ignoring capitals" means the plain letters A to Z. Other letters are compared as typed, because SQLite and PostgreSQL fold them differently; the list order has the same limit.
    violation: 409 {"detail": "A room named \"Orchid\" already exists."}; no room is added.
    source: AC1.1.2, Q1
  - id: BR2.4
    statement: A room's name is saved with spaces at the start and end removed and its capital letters as typed, and the new room is answered with 201 and its id, name and capacity.
    category: policy
    applies_to: Room, POST /api/v1/rooms
    trigger: a valid request to create a room
    logic: IF the request is valid and the name is free THEN save the room with the trimmed name and answer 201 with the saved room; it appears in the next list.
    violation: not applicable.
    source: AC1.1.1, Q1
  - id: BR2.5
    statement: The room list shows every room that exists now, with its name and capacity, in name order ignoring capital letters; no rooms is an empty list, not an error.
    category: policy
    applies_to: GET /api/v1/rooms, RoomList
    trigger: the page loads or the list is reloaded
    logic: IF there are rooms THEN answer 200 with all of them ordered by name ignoring capitals and the page shows name and capacity; IF there are none THEN answer 200 with an empty list and the page says "No rooms yet. Add the first room below." in its own state, different from the error state.
    violation: not applicable; a failed request shows the error state with the detail message and Try again.
    source: AC1.2.1, AC1.2.2
  - id: BR2.6
    statement: The name the person enters is kept in the browser, so it is still there after a reload, and is sent as the X-User header on every request after it is entered.
    category: policy
    applies_to: EnteredName, NameField
    trigger: the person types a name, or the page loads
    logic: IF a name has been entered (spaces at the start and end removed, not empty) THEN save it in the browser and send it as X-User on every request (a name with letters a header cannot carry, such as Chinese or Arabic letters, is sent percent-encoded and the API decodes it, so it is never lost or makes a request fail); IF the page loads and a saved name exists THEN fill the field with it; IF the field is cleared THEN remove the saved name and send no X-User.
    violation: not applicable.
    source: AC4.1.1, Q2
  - id: BR2.7
    statement: An action that needs a name is held back until a name is entered: the page shows "Enter your name first" under the field, moves focus to it, and sends nothing.
    category: constraint
    applies_to: NameField, WebApp
    trigger: the person starts an action that needs a name (booking in U3, cancelling in U4) with no name entered
    logic: IF no name is entered THEN show the field error, move focus to the NameField, and send no request. The check takes nothing and answers whether a name is entered; the caller sends its request only when it answers yes. U3 and U4 verify the end-to-end outcome (nothing is sent) for booking and cancelling. This Unit builds the field, its error state and a check that U3 and U4 call; creating and listing rooms need no name.
    violation: not applicable.
    source: AC4.1.2
  - id: BR2.8
    statement: A refused room keeps what the person typed and shows the detail message; an added room clears the form, reloads the list and says "Added <name>.".
    category: policy
    applies_to: RoomForm
    trigger: the person submits the add-room form
    logic: IF the API refuses the request THEN show its detail under the form with role "alert", move focus to the name field when the detail starts with "Room name" or says the name is taken, and to the capacity field when it starts with "Capacity", and keep the typed values; IF the API answers 201 THEN clear the form, reload the list and say "Added <name>." in the status area; while waiting the button reads "Adding..." and is disabled.
    violation: not applicable.
    source: AC1.1.1, AC1.1.3, BR1.5
```

## Rules summary

| Rule | What it says | Applies to |
|---|---|---|
| BR2.1 | Blank room name refused with 400 | Api |
| BR2.2 | Capacity must be a whole number of at least 1, else 400 | Api |
| BR2.3 | Names unique ignoring capitals and edge spaces; database enforces, API checks first; 409 | Store, Api |
| BR2.4 | Name saved trimmed with capitals as typed; 201 with the room | Api, Store |
| BR2.5 | List all rooms in name order; none is an empty list with its own message | Api, WebApp |
| BR2.6 | Name kept in the browser and sent as X-User | WebApp |
| BR2.7 | Name-needing actions held back with a field error | WebApp |
| BR2.8 | Refused room keeps typed values; added room clears and reloads | WebApp |

## Sources

- stories.md (user-stories): US1.1, US1.2, US4.1 with AC1.1.1 to AC1.2.2, AC4.1.1, AC4.1.2
- requirements.md (requirements-analysis): FR1.1, FR1.2, FR4.1, FR4.4, NFR2
- interaction-spec.md (refined-mockups): RoomList, RoomForm, NameField states
- contract-summary.md (contract-design): `POST` and `GET /api/v1/rooms`, 400 and 409
- rules.md of u1-skeleton: BR1.5 (error shape, shared display)
- [Q1], [Q2] and [Q3] answers in functional-design-questions.md

## Assumptions & Open Questions

- [assumption] The room list is ordered by name ignoring capitals; no story or contract fixes an order.
- [assumption] Creating and listing rooms need no name in `X-User`, since the stories ask for one only when booking or cancelling and the requirements let anyone create a room.
