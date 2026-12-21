# Interaction Spec

Component-level specification for the single page. Components are plain React functions in plain JavaScript; all styles live in `src/styles.css`.

## ApiBadge

| Field | Value |
|---|---|
| Component | ApiBadge |
| Description | Shows whether the page can reach the API (US4.2) |
| Category | feedback |

| State | Description | Trigger |
|---|---|---|
| loading | "Checking API..." | page load, before `GET /api/health` answers |
| connected | "API connected" with a check icon | health answers `{"status": "ok"}` |
| error | "API not reachable" with a warning icon | health fails or times out |

Accessibility: `role="status"` (polite live region); text and icon carry the state, not colour alone.

## NameField

| Field | Value |
|---|---|
| Component | NameField |
| Description | Holds the user's name; sent as `X-User` (US4.1) |
| Category | input |

| State | Description | Trigger |
|---|---|---|
| default | Empty or the stored name | page load |
| focus | Visible 2 px outline | Tab or click |
| error | "Enter your name first" under the field | Book or Cancel pressed with no name |

Props: `value` (string, required), `onChange` (function, required).
Accessibility: visible `label` "Your name", `aria-describedby` to the hint and error text; on the error, focus moves to the field.

## RoomList

| Field | Value |
|---|---|
| Component | RoomList |
| Description | Table of rooms with a Remove button per row (US1.2, US1.3) |
| Category | display |

| State | Description | Trigger |
|---|---|---|
| loading | "Loading rooms..." | fetch in progress |
| empty | "No rooms yet. Add the first room below." | zero rooms |
| error | "Could not load rooms: <detail>" and Try again | request failed |
| populated | Name, capacity, Remove | rooms returned |

Responsive: below 768 px each row stacks as label: value with Remove under it.
Accessibility: native `table` with `th scope`; Remove buttons named "Remove Orchid" via `aria-label`; the status text sits in an `aria-live="polite"` region.

## RoomForm

| Field | Value |
|---|---|
| Component | RoomForm |
| Description | Adds a room (US1.1) |
| Category | input |

States: default; submitting (button "Adding...", disabled); error (`detail` shown under the form, typed values kept, `role="alert"`); success (form clears, list reloads, "Added Orchid." in the status region).
Validation: on submit, the server answers; the page shows its `detail`. Name is required; capacity is a whole number of at least 1.
Accessibility: labels above inputs; the error names the field and focus moves to it.

## ConfirmDialog (remove room, cancel booking)

| Field | Value |
|---|---|
| Component | ConfirmDialog |
| Description | Confirms a destructive action and says what will happen (AC1.3.2, AC3.2.1) |
| Category | feedback |

States: closed; open (title, consequence text, a destructive primary button and a safe "Keep" button); working (primary disabled, "Removing..."); error (`detail` shown inside, dialog stays open).
Accessibility: native `dialog` element with `aria-labelledby` and `aria-describedby`; focus goes to the safe "Keep" button on open and returns to the trigger on close; Escape closes it; focus is trapped while open.

## BookingForm

| Field | Value |
|---|---|
| Component | BookingForm |
| Description | Books a room for a date, start and end (US2.1, US2.2) |
| Category | input |

| State | Description | Trigger |
|---|---|---|
| default | Room, date, start, end, "Booking as <name>" | page load |
| weekend | Hint under the date, Book disabled | a Saturday or Sunday is picked |
| submitting | Button "Booking...", disabled | submit |
| conflict | Alert "This room is already booked ..." | 409 |
| rejected | Alert with the `detail` message | any other 4xx |
| success | Status "Booked <room>, <day> <start> to <end>." | 201 |
| no-rooms | Form disabled, "Add a room first." | zero rooms |

Rules: start list 08:00 to 17:30, end list 08:30 to 18:00, 30-minute steps; the end list only offers times after the chosen start; times are sent as local ISO 8601 strings with no time zone. The 409 and other rejections keep the form values.
Accessibility: native `select` and `input type="date"`; the alert uses `role="alert"`; focus stays in the form after an error.

## MyBookings

| Field | Value |
|---|---|
| Component | MyBookings |
| Description | The entered name's bookings, with Cancel (US3.1, US3.2) |
| Category | display |

States: loading; empty ("You have no bookings."); error (with Try again); populated; no-name ("Enter your name to see your bookings."). Ended bookings show no Cancel button.
Accessibility: same table pattern as RoomList; Cancel buttons named "Cancel Orchid, Mon 21 Dec 10:00".

## Flow: book a room

1. Page, name entered, rooms loaded: pick room, date, start, end; press Book.
2. System: `POST /api/bookings` with `X-User`.
3. Success: status message, My bookings reloads. 409: conflict alert with the clash window. Other rejection: the `detail` message.

Error paths: no name: field error, nothing sent. API down: badge reads "API not reachable" and requests show the failure as a text message.

## Sources

- stories.md (user-stories) and requirements.md (requirements-analysis)
- [Q1] and [Q2] answers in refined-mockups-questions.md
- component-spec-template.md (design knowledge)

## Assumptions & Open Questions

None.
