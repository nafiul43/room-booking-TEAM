# Mockups

One long page, as chosen in [Q1]. Time entry uses a date picker and half-hour lists, as chosen in [Q2]. There was no rough-mockups stage, so these are drawn directly from stories.md and requirements.md. The text diagrams are mid-fidelity and grayscale; real labels are used.

## Page map (top to bottom)

```
+--------------------------------------------------------------+
| Room Booker                      [ API connected ]           |  header (US4.2)
| Your name: [ Sam________ ]                                   |  (US4.1)
+--------------------------------------------------------------+
| Rooms                                                        |  section 1
| Booking                                                      |  section 2
| My bookings                                                  |  section 3
| (Could Have) Free times, Find a room                         |  section 4
+--------------------------------------------------------------+
```

A skip link ("Skip to content") comes first. The three section headings are `h2` anchors under one `h1`. Section order follows the usual task order: rooms exist first, then booking, then your own bookings (stories.md, Dependencies).

## Header (US4.1, US4.2, FR4.4, FR4.6)

```
Room Booker                                 [ API connected ]
Your name: [ Sam__________ ]   Bookings are recorded under this name.
```

- Badge text is "API connected" or "API not reachable" (AC4.2.1, AC4.2.2). The state is shown by text and an icon, never by colour alone.
- The name is entered once and kept in the browser; every request then sends `X-User: <name>` (AC4.1.1).
- With no name, Book and Cancel do not send anything; the page shows "Enter your name first" next to the name field and moves focus to it (AC4.1.2).

## Section 1: Rooms (US1.1, US1.2, US1.3, FR1.1 to FR1.3, FR4.1)

```
Rooms
+----------------------+-----------+------------------+
| Name                 | Capacity  |                  |
+----------------------+-----------+------------------+
| Fern                 | 4         | [ Remove ]       |
| Orchid               | 8         | [ Remove ]       |
+----------------------+-----------+------------------+

Add a room
Name      [ Orchid_______ ]
Capacity  [ 8 ]
[ Add room ]
```

States:
- Loading: "Loading rooms..." inside the section (the heading stays).
- Empty: "No rooms yet. Add the first room below." (AC1.2.2), different from an error.
- Error: "Could not load rooms: <detail>" with a "Try again" button.
- Success: the table above (AC1.2.1).
- Add errors (AC1.1.2, AC1.1.3): the `detail` message appears under the form, naming the field or saying the name is taken; what was typed stays in the fields.
- Remove with future bookings (AC1.3.2): a confirmation dialog reads "Remove Orchid? 2 upcoming bookings will be cancelled: Mon 10:00 to 11:00 (Sam), ... Past bookings are kept as history." Buttons: "Remove room" (destructive) and "Keep room". With no upcoming bookings the same dialog says nothing will be cancelled. [amended in contract-design: the dialog reads "Remove Orchid? 2 upcoming bookings will be cancelled. Past bookings are kept as history." and shows only the count, because the page cannot read other people's bookings.]
- Remove not found (AC1.3.3): the `detail` message is shown and the list reloads.

## Section 2: Booking (US2.1, US2.2, FR2.1 to FR2.6, FR4.2, FR4.5)

```
Book a room
Room   [ Orchid (8) v ]
Date   [ 2026-12-21 ]
Start  [ 10:00 v ]     End  [ 11:00 v ]
Booking as: Sam
[ Book room ]

(error, 409)
! This room is already booked from 10:00 to 11:00. Pick another time or room.
```

- Room list shows name and capacity. Date is a native date picker. Start lists run 08:00 to 17:30 and end lists 08:30 to 18:00, in 30-minute steps, so bad times cannot be picked (AC2.1.3, AC2.1.4); the server still checks.
- Weekend dates: the page shows "Rooms can be booked Monday to Friday, 08:00 to 18:00" under the date and disables Book (AC2.1.2); the server still rejects and the `detail` message is shown if it is reached anyway.
- 409 (AC2.2.1): an alert reading "This room is already booked ..." plus the clash window from `detail`. It is text with an icon, and focus stays on the form.
- Other rejections (AC2.1.5, AC2.1.2 to AC2.1.4): the `detail` message in the same alert; the form keeps its values.
- Success: "Booked Orchid, Mon 21 Dec 10:00 to 11:00." and My bookings reloads. Slots that only touch an existing one are accepted (AC2.2.2).
- Loading: the button reads "Booking..." and is disabled until the answer arrives.
- Empty: with no rooms, the form is disabled and says "Add a room first."

## Section 3: My bookings (US3.1, US3.2, FR3.1 to FR3.3, FR4.3)

```
My bookings (Sam)
+--------+------------------+------------------+--------------+
| Room   | Start            | End              |              |
+--------+------------------+------------------+--------------+
| Orchid | Mon 21 Dec 10:00 | Mon 21 Dec 11:00 | [ Cancel ]   |
+--------+------------------+------------------+--------------+
```

- Shows only the bookings made under the entered name (AC3.1.1).
- Empty: "You have no bookings." (AC3.1.2).
- Loading and error follow the Rooms section pattern.
- Cancel asks "Cancel Orchid, Mon 10:00 to 11:00?" with "Cancel booking" and "Keep booking" (AC3.2.1). On a refusal (not yours, not found, already ended: AC3.2.2, AC3.2.3) the `detail` message is shown and the list reloads.
- Ended bookings are shown without a Cancel button [assumption: they cannot be cancelled].

## Section 4: Free times and Find a room (Could Have: US5.1, US5.2, FR5.1, FR5.2)

Built only if time allows; drawn so the layout leaves room for it.

```
Free times      Room [ Orchid v ]  Date [ 2026-12-21 ]
  Free: 08:00 to 10:00, 11:00 to 18:00        (AC5.1.1)
  Saturday: "Rooms cannot be booked that day." (AC5.1.2)

Find a room     People [ 6 ]  Date [ ... ]  Start [ v ]  End [ v ]
  Orchid (8)                                  (AC5.2.1)
  "No room fits." (AC5.2.2)
```

## Responsive behaviour

- Below 768 px: everything is one column; tables become stacked rows (label: value), and Remove and Cancel buttons sit under each row.
- 768 px and wider: the layout above, content width capped at about 960 px.
- Touch targets are at least 44 by 44 px.

## Sources

- stories.md (user-stories): US1.1 to US5.2 and their acceptance criteria
- requirements.md (requirements-analysis): FR1 to FR5, NFR1 to NFR6
- team-practices.md (practices-discovery): plain JavaScript React, all styles in `src/styles.css`, no CSS framework or UI kit, `X-User` header, errors shown from `detail`, a 409 saying clearly the room is already booked
- [Q1] and [Q2] answers in refined-mockups-questions.md

## Assumptions & Open Questions

- [assumption] Ended bookings show no Cancel button, matching AC3.2.3.
- [assumption] The name is stored in the browser's local storage between visits.
- [assumption] Section 4 is drawn but only built if the Could Have stories are taken up.
- [assumption] There was no rough-mockups stage, so no earlier wireframes or flows exist to carry forward.
- Open: how to show a start in the past in the form (AC2.1.5). The server rejects it and the page shows its `detail` message; no client-side blocking is specified.

## Assumption Confirmation

A. Accept assumptions
B. Convert to follow-up questions

[Answer]: A
