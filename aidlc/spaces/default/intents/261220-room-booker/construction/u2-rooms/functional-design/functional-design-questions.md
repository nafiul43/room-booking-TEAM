# Functional Design Questions: u2-rooms

Source: unit-of-work.md (U2), the stories US1.1, US1.2 and US4.1 with their criteria, contract-summary.md (`POST` and `GET /api/v1/rooms`, and its open question about removed rooms), and the interaction spec for RoomList, RoomForm and NameField. Already settled: a room has a name and a capacity (a whole number of at least 1); a blank name or bad capacity is refused with a `detail` message; a duplicate name is refused with 409; an empty list says there are no rooms yet; the name is sent as `X-User` on every request.

## Q1. [Trade] When are two room names "the same"?

Why it matters: AC1.1.2 says a second "Orchid" is refused. People also type "orchid" or " Orchid ". The Store has to enforce this, so the rule must be exact.

A. Same ignoring capital letters and spaces at the start and end: "orchid" and " Orchid " count as the same room as "Orchid". Prevents look-alike rooms; the database needs a case-insensitive unique rule, which is a little more SQL on SQLite and on PostgreSQL.
B. Exactly the same characters: "Orchid" and "orchid" are two rooms. Simplest unique rule, but the list can hold rooms that look alike.
X. Other (please specify)

[Answer]: A

## Q2. [Trade] Should the page remember the name after a reload?

Why it matters: AC4.1.1 says "enter the name once", and every request after that sends `X-User`. The stories do not say whether "once" means once per page visit or once per browser.

A. Remember it in the browser (local storage), so the name is still there after a reload or a new day. Fewer steps for staff; the name stays on a shared computer until changed.
B. Keep it only while the page is open; a reload asks again. Nothing is stored, but people retype it often.
X. Other (please specify)

[Answer]: A

## Q3. [Design] Can the name of a removed room be used again?

Why it matters: the contract's open question. Removing a room keeps its past bookings as history (U4). If the removed room's name stays reserved, nobody can ever re-create "Orchid".

A. Yes: names must be unique only among rooms that exist now, so a removed room's name is free again. Matches how staff think about rooms; U4 then decides how history keeps the old name.
B. No: a name is never reused, even after removal. Simpler history, but a typo room can never be fixed by removing and re-adding it.
X. Other (please specify)

[Answer]: A
