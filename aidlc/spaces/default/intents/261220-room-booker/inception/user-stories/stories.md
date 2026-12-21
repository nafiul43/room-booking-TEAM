# User Stories

Persona for every story: **Staff member** (see personas.md). Breakdown: one story per user-visible action. [Q2] Priorities use MoSCoW from requirements.md. The MVP boundary is decided in Delivery Planning.

## Rooms

### US1.1 Create a room (Must Have)

As a Staff member, I want to create a room with a name and a capacity, so that it can be booked. [FR1.1]

- **AC1.1.1** Given no room named "Orchid" exists, When I create "Orchid" with capacity 8 on the rooms page, Then it is saved and appears in the room list.
- **AC1.1.2** Given a room named "Orchid" exists, When I create another room named "Orchid", Then it is rejected with a `{"detail": "<message>"}` error that says the name is taken, and no room is added. [assumption: names are unique]
- **AC1.1.3** Given a blank name or a capacity that is not a whole number of at least 1, When I submit, Then it is rejected with a `{"detail": "<message>"}` error naming the field, and what I typed stays on the page.

INVEST: independent of other stories; small (one form and one list entry); testable by the criteria above.

### US1.2 See all rooms (Must Have)

As a Staff member, I want to see every room with its capacity, so that I can pick one that fits my meeting. [FR1.2]

- **AC1.2.1** Given two rooms exist, When I open the rooms page, Then both are shown with name and capacity.
- **AC1.2.2** Given no rooms exist, When I open the rooms page, Then it says there are no rooms yet, which is different from an error.

### US1.3 Remove a room (Must Have)

As a Staff member, I want to remove a room, so that the list only holds rooms that exist. [FR1.3] [Q4]

- **AC1.3.1** Given room "Orchid" has a booking tomorrow and one last week, When I remove it, Then it leaves the room list, tomorrow's booking is cancelled, and last week's booking is kept as history.
- **AC1.3.2** Given room "Orchid" has a booking tomorrow, When I try to remove it, Then the page says how many upcoming bookings will be cancelled and asks me to confirm before removing. [amended in contract-design: a count, not a list, because the page cannot read other people's bookings]
- **AC1.3.3** Given a room that does not exist, When a removal is requested, Then the answer is a `{"detail": "<message>"}` error saying the room was not found.

## Booking

### US2.1 Book a room for a time slot (Must Have)

As a Staff member, I want to book a room for a start and end time, so that I have it for my meeting. [FR2.1] [FR2.3] [FR2.4] [FR2.5] [FR2.6] [FR4.2] [NFR3]

- **AC2.1.1** Given room "Orchid" is free on Monday 10:00 to 11:00 and my name is Sam, When I book it, Then the booking is saved for Sam.
- **AC2.1.2** Given a booking from Saturday 10:00 to 11:00, When I submit it, Then it is rejected with a message naming the business hours (08:00 to 18:00, Monday to Friday).
- **AC2.1.3** Given a booking from Monday 17:00 to 19:00, When I submit it, Then it is rejected for ending after 18:00; and Given Monday 08:00 to 18:00 with the room free, Then it is saved.
- **AC2.1.4** Given a booking from 10:15 to 11:00, When I submit it, Then it is rejected with a message saying times must be on the hour or half hour.
- **AC2.1.5** Given a booking whose end is not after its start, a start in the past, or a room that does not exist, When I submit it, Then it is rejected with a `{"detail": "<message>"}` error. [assumption: a start earlier than the current office time counts as the past]

### US2.2 Be told clearly when a room is already booked (Must Have)

As a Staff member, I want a clear message when the room I picked is taken, and never to end up double-booked, so that I can choose another slot with confidence. [FR2.2] [FR4.5] [NFR1] [NFR2]

- **AC2.2.1** Given Sam holds "Orchid" 10:00 to 11:00, When Alex books "Orchid" 10:30 to 11:30, Then the answer is 409 and the page shows a message saying the room is already booked.
- **AC2.2.2** Given Sam holds "Orchid" 10:00 to 11:00, When Alex books "Orchid" 11:00 to 12:00, Then the booking is saved, because slots that only touch do not overlap.
- **AC2.2.3** Given two people send overlapping bookings for the same room at the same moment, When both are processed, Then exactly one is saved and the other is answered 409.
- **AC2.2.4** Given an overlapping booking inserted straight into the database, When the insert runs, Then the database rejects it, on SQLite and on PostgreSQL.

## Your own bookings

### US3.1 See my bookings (Must Have)

As a Staff member, I want to see only the bookings made under my name, so that I know what I have booked. [FR3.1] [FR4.3]

- **AC3.1.1** Given Sam has two bookings and Alex has one, When Sam opens "my bookings", Then only Sam's two are shown, with room, start and end.
- **AC3.1.2** Given I have no bookings, When I open "my bookings", Then it says I have none, which is different from an error.

### US3.2 Cancel one of my bookings (Must Have)

As a Staff member, I want to cancel one of my bookings, so that the room is free for someone else. [FR3.2] [FR3.3]

- **AC3.2.1** Given Sam holds "Orchid" 10:00 to 11:00, When Sam cancels it, Then it disappears from Sam's bookings and Alex can book that slot.
- **AC3.2.2** Given Sam holds a booking, When Alex tries to cancel it, Then it is kept and the answer is a `{"detail": "<message>"}` error.
- **AC3.2.3** Given a booking that does not exist or has already ended, When a cancel is requested, Then the answer is a `{"detail": "<message>"}` error. [assumption: ended bookings cannot be cancelled]

## Using the pages

### US4.1 Give my name once (Must Have)

As a Staff member, I want to enter my name once instead of signing in, so that my bookings are recorded under it. [FR4.4]

- **AC4.1.1** Given I open any page for the first time, When I enter the name "Sam", Then every request after that sends `X-User: Sam`.
- **AC4.1.2** Given I have not entered a name, When I try to book or cancel, Then the page asks for my name first and sends nothing.

### US4.2 See that the API is connected (Must Have)

As a Staff member, I want a badge that says whether the page can reach the service, so that I know whether what I see is live. [FR4.6]

- **AC4.2.1** Given the API is running, When the page loads, Then the badge reads "API connected".
- **AC4.2.2** Given the API is stopped, When the page loads, Then the badge reads "API not reachable".

## Stretch (Could Have)

### US5.1 See when a room is free on a day (Could Have)

As a Staff member, I want to see when a room is free on a given day, so that I can pick a slot without trying and failing. [FR5.1]

- **AC5.1.1** Given "Orchid" is booked 10:00 to 11:00 on Monday, When I look at Monday, Then the free periods inside 08:00 to 18:00 are 08:00 to 10:00 and 11:00 to 18:00.
- **AC5.1.2** Given a Saturday, When I look at it, Then the page says rooms cannot be booked that day.

### US5.2 Find a room that fits my group at a time (Could Have)

As a Staff member, I want to find a room that holds my group and is free at a given time, so that I do not check rooms one by one. [FR5.2]

- **AC5.2.1** Given "Orchid" holds 8 and is free 10:00 to 11:00, and "Fern" holds 4, When I look for a room for 6 people at 10:00 to 11:00, Then only "Orchid" is listed.
- **AC5.2.2** Given no room fits, When I search, Then the page says none fits, which is different from an error.

## Dependencies

- US2.1, US2.2, US3.1 and US3.2 need at least one room, so a room exists through US1.1 first.
- Every story that shows an error message relies on the shared error display in US2.2.

## Sources

- requirements.md (requirements-analysis): FR1 to FR5, NFR1 to NFR3
- [Q1] [Q2] answers in `user-stories-questions.md`
- team-practices.md (practices-discovery): Given/When/Then and test-first posture
