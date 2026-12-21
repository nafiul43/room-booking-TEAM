# Refined Mockups Questions

Source: stories.md (US1.1 to US5.2), requirements.md (FR4, NFR2), and the team's rules (plain CSS only in `src/styles.css`, no CSS framework or UI kit, plain-JavaScript React). This workflow has no earlier rough-mockups stage, so the mockups are designed directly from the stories. Everything else is settled by default and recorded as an assumption in the mockups: every screen handles loading, empty, error and success states; WCAG 2.1 AA; one layout that stacks to a single column below 768 px.

## Q1. [Design] How do people move between the rooms, booking and my-bookings pages?

Why it matters: the vision asks for a web page for each of these, so this sets the shape of every screen.

A. A top bar with three links (Rooms, Book a room, My bookings), with the name field and the "API connected" badge in the same bar on every page
B. One long page with the three sections stacked, no separate pages
X. Other (please specify)

[Answer]: B

## Q2. [Design] How do people enter the start and end of a booking?

Why it matters: bookings must start and end on the hour or half hour between 08:00 and 18:00 on a weekday, so the input can either prevent bad times or report them after submit.

A. A date picker plus start and end lists in half-hour steps from 08:00 to 18:00, so invalid times cannot be picked (the server still checks)
B. Free-typed date and time fields, with the rules reported after submit
X. Other (please specify)

[Answer]: A

## Consolidated Summary Confirmation

- Layout: one long page. Order top to bottom: header (name field, "API connected" badge), Rooms (list, add form, remove), Book a room (room, date, start, end, submit), My bookings (list, cancel). Sections have anchor headings; no separate pages (Q1 = B).
- Time entry: a date picker plus start and end lists in half-hour steps from 08:00 to 18:00, so invalid times cannot be picked; the server still checks and its `detail` message is shown (Q2 = A).
- Defaults applied without asking: loading, empty, error and success states on every section; a 409 shows "already booked" clearly; remove-room and cancel ask for confirmation; WCAG 2.1 AA (labels, keyboard, visible focus, live regions, not colour alone); one column below 768 px; all styles in `src/styles.css`, no UI kit.

Does this all look correct before I generate the artifact?

[Answer]: Looks correct
