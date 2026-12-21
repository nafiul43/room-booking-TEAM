# Bolt Plan

A Bolt is one build pass over a piece of the work, ending in something that runs. There is one Bolt per Unit [Q1], four in all, in the only order the dependency chain allows (u1-skeleton, u2-rooms, u3-booking, u4-my-bookings). No Bolts can be built at the same time. The walking skeleton is the smallest working slice that runs from the page to the API and proves the whole thing hangs together.

Every Bolt follows the team's rule: write the test first for every behaviour, never change an existing assertion to make a test pass, and finish with `make verify` green (ruff, backend tests, frontend tests, frontend build).

## Bolt 1: u1-skeleton (walking skeleton)

- **Units.** u1-skeleton (U1).
- **Walking skeleton.** Yes. It proves the page, the Vite dev proxy for `/api`, the FastAPI app and the database module are wired together.
- **Definition of Done.** `GET /api/health` answers `{"status": "ok"}`; the page shows the "API connected" badge, or "API not reachable" when the API is stopped; the Makefile has `setup`, `backend`, `frontend`, `test` and `verify`; `make verify` passes from a clean checkout; each behaviour had its test written first.
- **Confidence hypothesis.** The three blocks (WebApp, Api, Store) and both test tools work together end to end, so later Bolts only add features.
- **Expected demo.** Start the API and the page; the page shows "API connected"; stop the API and reload; it shows "API not reachable".
- **Integrated check.** `make verify`.

## Bolt 2: u2-rooms

- **Units.** u2-rooms (U2).
- **Definition of Done.** A room can be created and listed through the page; a duplicate name is refused by the database and shown as a message; a blank name or a capacity under 1 is refused with a `detail` message; the entered name is kept and sent as `X-User`; `make verify` passes.
- **Confidence hypothesis.** Rooms are stored, listed and shown through all three blocks, and the shared error display shows the API's `detail` messages.
- **Expected demo.** Enter a name, add "Orchid" with capacity 8, see it listed, try adding "Orchid" again and see the message.

## Bolt 3: u3-booking

- **Units.** u3-booking (U3).
- **Definition of Done.** A room can be booked for a time slot; every time rule is refused with a clear message (weekday 08:00 to 18:00, hour or half hour, end after start, not in the past, room exists); an overlap is answered 409 and the page says the room is already booked; slots that only touch are accepted; the database itself rejects an overlapping insert on both SQLite and PostgreSQL, with a test that proves it; two simultaneous overlapping requests save exactly one; `make verify` passes.
- **Confidence hypothesis.** The no-overlap rule cannot be bypassed: it holds in the database, on both databases, even under simultaneous requests. This is the biggest worry [Q2], so it is proven here.
- **Expected demo.** Sam books Orchid 10:00 to 11:00; Alex tries 10:30 to 11:30 and sees "already booked"; Alex books 11:00 to 12:00 and it works.

## Bolt 4: u4-my-bookings

- **Units.** u4-my-bookings (U4).
- **Definition of Done.** Only the entered name's bookings are listed; cancelling frees the slot; someone else's booking and an ended booking cannot be cancelled; removing a room cancels its future bookings and keeps past ones, after a confirmation that shows the count of upcoming bookings (`upcoming_bookings` on each room); `make verify` passes.
- **Confidence hypothesis.** The whole in-scope list works through the page, so the app is ready to deploy.
- **Expected demo.** Sam sees only Sam's bookings, cancels one and Alex books the freed slot; removing Orchid shows "2 upcoming bookings will be cancelled" and removes it.

## Not planned

US5.1 and US5.2 (free times, find a room) are Deferred and in no Bolt. Docker Compose and the CI pipeline are Operation work.

## Sources

- unit-of-work.md, unit-of-work-dependency.md and unit-of-work-story-map.md (units-generation)
- contract-summary.md (contract-design), mockups.md, stories.md, requirements.md
- team-practices.md (practices-discovery): walking skeleton, test first, `make verify`
- [Q1] and [Q2] answers in delivery-planning-questions.md

## Assumptions & Open Questions

None.
