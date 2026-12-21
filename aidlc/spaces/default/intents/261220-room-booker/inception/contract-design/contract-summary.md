# Contract Summary

One boundary needs a formal contract: the page calls the API. The routes are built a slice at a time, so each Unit adds its own part of the one spec below. Nothing outside the system consumes the API. The Api to Store boundary is a Python module inside one process, so its functions are settled in Functional Design.

## Contracts

| # | Provider Unit | Consumer | Mechanism | Owner |
|---|---|---|---|---|
| C1 | u1-skeleton, u2-rooms, u3-booking, u4-my-bookings (the Api component; each Unit adds its routes) | WebApp (the React page, in the same Units) | Synchronous REST over HTTP, JSON | Api (the Unit that adds a route owns that route's part of the spec) |

## C1: WebApp to Api

Versioned routes start with `/api/v1` [Q1]; the health route stays `GET /api/health` as the technical environment names it, so every route still starts with `/api`. The user's name is sent in the `X-User` header [Q2]. Times are local office time as ISO 8601 strings with no time zone. Errors are always `{"detail": "<message>"}`.

Which Unit adds what: U1 the health route; U2 `POST` and `GET /api/v1/rooms`; U3 `POST /api/v1/bookings`; U4 `GET /api/v1/bookings`, `DELETE /api/v1/bookings/{id}`, `DELETE /api/v1/rooms/{id}` and the `upcoming_bookings` count on each room in `GET /api/v1/rooms`.

Removing a room (R-01, decided by the person): the page cannot read other people's bookings, so the remove confirmation shows only a count, taken from `upcoming_bookings` on the room list: "Remove Orchid? 2 upcoming bookings will be cancelled. Past bookings are kept as history." AC1.3.2 is amended in stories.md to ask for the count, not the list, and the remove dialog text in mockups.md follows.

```yaml
openapi: 3.0.3
info:
  title: Room Booker API
  version: "1"
paths:
  /api/health:
    get:
      summary: Is the API up (U1)
      responses:
        "200":
          description: Up
          content:
            application/json:
              schema:
                type: object
                properties:
                  status: { type: string, enum: [ok] }
  /api/v1/rooms:
    get:
      summary: List rooms (U2)
      responses:
        "200":
          description: All rooms, possibly an empty list
          content:
            application/json:
              schema:
                type: array
                items: { $ref: "#/components/schemas/Room" }
    post:
      summary: Create a room (U2)
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [name, capacity]
              properties:
                name: { type: string }
                capacity: { type: integer, minimum: 1 }
      responses:
        "201": { description: Created, content: { application/json: { schema: { $ref: "#/components/schemas/Room" } } } }
        "400": { $ref: "#/components/responses/Error" }
        "409": { description: A room with that name exists, content: { application/json: { schema: { $ref: "#/components/schemas/Error" } } } }
  /api/v1/rooms/{id}:
    delete:
      summary: Remove a room; its bookings not yet ended are cancelled, ended ones kept (U4)
      parameters: [{ name: id, in: path, required: true, schema: { type: integer } }]
      responses:
        "204": { description: Removed }
        "404": { $ref: "#/components/responses/Error" }
        "503": { description: Another booking held the write turn for longer than the wait (5 seconds); nothing changed, try again, content: { application/json: { schema: { $ref: "#/components/schemas/Error" } } } }
  /api/v1/bookings:
    get:
      summary: Bookings of the name in X-User only (U4)
      parameters: [{ $ref: "#/components/parameters/XUser" }]
      responses:
        "200":
          description: The caller's bookings, possibly empty
          content:
            application/json:
              schema:
                type: array
                items: { $ref: "#/components/schemas/Booking" }
        "400": { $ref: "#/components/responses/Error" }
    post:
      summary: Book a room (U3)
      parameters: [{ $ref: "#/components/parameters/XUser" }]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [room_id, start, end]
              properties:
                room_id: { type: integer }
                start: { type: string, example: "2026-12-21T10:00" }
                end: { type: string, example: "2026-12-21T11:00" }
      responses:
        "201": { description: Booked, content: { application/json: { schema: { $ref: "#/components/schemas/Booking" } } } }
        "400": { $ref: "#/components/responses/Error" }
        "404": { $ref: "#/components/responses/Error" }
        "409": { description: The room is already booked in that time, content: { application/json: { schema: { $ref: "#/components/schemas/Error" } } } }
        "503": { description: Another booking held the write turn for longer than the wait (5 seconds); try again, content: { application/json: { schema: { $ref: "#/components/schemas/Error" } } } }
  /api/v1/bookings/{id}:
    delete:
      summary: Cancel one of your bookings (U4)
      parameters:
        - { $ref: "#/components/parameters/XUser" }
        - { name: id, in: path, required: true, schema: { type: integer } }
      responses:
        "204": { description: Cancelled }
        "400": { $ref: "#/components/responses/Error" }
        "403": { description: Not your booking, content: { application/json: { schema: { $ref: "#/components/schemas/Error" } } } }
        "404": { description: No such booking, or it has already ended, content: { application/json: { schema: { $ref: "#/components/schemas/Error" } } } }
components:
  parameters:
    XUser:
      name: X-User
      in: header
      required: true
      schema: { type: string }
  responses:
    Error:
      description: Request refused
      content:
        application/json:
          schema: { $ref: "#/components/schemas/Error" }
  schemas:
    Error:
      type: object
      required: [detail]
      properties:
        detail: { type: string }
    Room:
      type: object
      properties:
        id: { type: integer }
        name: { type: string }
        capacity: { type: integer }
        upcoming_bookings:
          type: integer
          description: How many bookings for this room have an end later than now (not yet ended, including one in progress), all people together. Added in U4. The remove confirmation shows only this count.
    Booking:
      type: object
      properties:
        id: { type: integer }
        room_id: { type: integer }
        room_name: { type: string }
        user_name: { type: string }
        start: { type: string }
        end: { type: string }
```

Failure behaviour: the page shows the `detail` message of every error; a 409 on booking shows that the room is already booked. If the API cannot be reached the page shows "API not reachable". There is no retry: a failed request is shown to the person, who can try again. Bad input (blank or non-numeric values, an end not after the start, a start in the past, a time off the half hour, a weekend or out-of-hours slot) is refused with 400 and the `detail` message; a malformed body the framework rejects first may come back as 422, still with a `detail`. Booking a room answers 503 `{"detail": "The system is busy. Please try again."}` when another booking holds the write turn for more than 5 seconds (added by u3-booking); its 201, 400, 404 and 409 answers are unchanged.

## Contract ownership rules

- Api owns the spec. WebApp is the only consumer and never reads the database.
- Additive changes (a new route, a new response field) are safe: the page ignores fields it does not know.
- A breaking change is agreed in a pull request that updates the page and the API together and moves the path to `/api/v2`.
- Every route has a test written first that pins its status codes and the `detail` shape.

## Open questions

| Contract | Question | Blocks |
|---|---|---|
| C1 | Whether a removed room's past bookings still show the room's name in My bookings (the response has `room_name`) | u4-my-bookings (Functional Design) |
| C1 | Whether room names must be unique among removed rooms too | u2-rooms (Functional Design) |

## Sources

- unit-of-work.md and unit-of-work-dependency.md (units-generation): the four Units and their order
- components.md (domain-design): WebApp, Api, Store and the entity shapes
- requirements.md (requirements-analysis): FR1 to FR4, NFR1, NFR2
- team-practices.md (practices-discovery): `/api` prefix, `X-User`, JSON `detail` errors, local ISO times, health route
- [Q1] and [Q2] answers in contract-design-questions.md

## Assumptions & Open Questions

- [assumption] The health route stays `GET /api/health` unversioned, as the technical environment states, while all other routes use `/api/v1`.
- [assumption] Create room answers 409 for a duplicate name, matching the conflict code used for bookings.
- [assumption] Removing a room and cancelling a booking both answer 204 with no body.
