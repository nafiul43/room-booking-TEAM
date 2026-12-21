# Functional Spec: u2-rooms

Stories implemented here: US1.1 (create a room), US1.2 (see all rooms) and US4.1 (give my name once). Remove a room (US1.3) is U4; booking is U3.

## Workflow: add a room

1. The person types a name and a capacity in the Rooms section and presses Add. The button reads "Adding..." and is disabled.
2. The page sends `POST /api/v1/rooms` with `{"name", "capacity"}` and the `X-User` header when a name is entered.
3. The API trims the name, refuses a blank name (BR2.1) or a capacity that is not a whole number of at least 1 (BR2.2) with 400, and refuses a name that an existing room already has, ignoring capitals and edge spaces, with 409 (BR2.3).
4. Otherwise Store saves the room and the API answers 201 with its id, name and capacity (BR2.4). The unique rule is also enforced by the database, so two requests for one new name at once save one room and answer the other 409.
5. On 201 the form clears, the list reloads and the status says "Added <name>." (BR2.8). On any refusal the typed values stay, the `detail` message shows under the form, and focus moves to the field it names (BR2.8, BR1.5).

## Workflow: list rooms

1. When the page loads (and after an add) the page sends `GET /api/v1/rooms`. While waiting the list says "Loading rooms...".
2. The API answers 200 with every room that exists now, ordered by name ignoring capitals (BR2.5).
3. With rooms, the table shows name and capacity. With none, it says "No rooms yet. Add the first room below." as its own state. When the request fails it shows "Could not load rooms: <detail>" with Try again.

## Workflow: enter my name

1. The header's NameField is filled from the browser's saved name when there is one (BR2.6).
2. When the person types a name it is trimmed and saved in the browser, and every later request sends it as `X-User`. Clearing the field removes it.
3. An action that needs a name (U3 booking, U4 cancelling) with no name entered shows "Enter your name first" under the field, moves focus to it and sends nothing (BR2.7). This Unit builds the field, that error state and the check; U3 and U4 call it.

## State: RoomList

| From | Event | To |
|---|---|---|
| (page load) | list requested | loading |
| loading | 200 with rooms | populated |
| loading | 200 with no rooms | empty |
| loading | request fails | error |
| error | Try again | loading |
| populated, empty | room added | loading (reload) |

## Entity relationship view

One entity, Room (see entities.md); no references yet.

```mermaid
graph LR
  Page[WebApp Rooms section] -->|POST and GET /api/v1/rooms| Api
  Api -->|insert, list, unique name| Store
  Page -->|X-User from the browser| Api
```

Text fallback: the page adds and lists rooms through the API; Store saves them and keeps names unique; the entered name is sent with every request.

## Rules summary (derived from rules.md)

BR2.1 and BR2.2 refuse bad input with 400; BR2.3 and BR2.4 keep names unique (ignoring capitals and edge spaces) and answer 201; BR2.5 lists rooms in name order with an empty state; BR2.6 and BR2.7 keep and send the name and hold back actions that need one; BR2.8 form behaviour on refusal and success.

## Sources

- stories.md (user-stories): US1.1, US1.2, US4.1
- unit-of-work.md and unit-of-work-story-map.md (units-generation): U2
- contract-summary.md (contract-design): `POST` and `GET /api/v1/rooms`
- components.md (domain-design): Room owned by Store
- interaction-spec.md and mockups.md (refined-mockups): RoomList, RoomForm, NameField
- the functional design of u1-skeleton: the shared error display and the `/api` and `detail` rules (BR1.5)
- [Q1], [Q2] and [Q3] answers in functional-design-questions.md

## Assumptions & Open Questions

- [assumption] The room list is ordered by name ignoring capitals (see rules.md).
- [assumption] Creating and listing rooms need no name in `X-User` (see rules.md).
