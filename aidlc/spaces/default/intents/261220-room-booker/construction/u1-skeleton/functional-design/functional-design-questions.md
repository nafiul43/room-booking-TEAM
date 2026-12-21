# Functional Design Questions: u1-skeleton

Source: unit-of-work.md (U1), the story US4.2 with its criteria AC4.2.1 and AC4.2.2, contract-summary.md (`GET /api/health`) and the earlier review findings. This Unit has no rooms or bookings, so there are no business rules about them yet. The design here is what the health route answers, what the badge shows and when, and what the shared error display does. Everything else is settled: the route answers `{"status": "ok"}`, the badge reads "API connected" or "API not reachable", and the page shell has the header, a skip link and the three section headings.

## Q1. [Trade] How long should the page wait for the health route before it shows "API not reachable"?

Why it matters: a stopped API can leave a request hanging, and the badge must say something in time. An earlier review noted that "times out" had no number.

A. 5 seconds. Long enough for a slow laptop, short enough that the badge changes before a person gives up.
B. 2 seconds. Faster to say "not reachable", but a slow start of the API may show a false alarm.
X. Other (please specify)

[Answer]: B

## Q2. [Trade] Should the badge check once, or keep checking?

Why it matters: AC4.2.1 and AC4.2.2 say what the badge reads "when the page loads". Rechecking is extra behaviour that no story asks for.

A. Check once when the page loads, and again only when the person reloads. Matches the criteria exactly; if the API goes down later, the badge stays "API connected" until reload, but every request that fails still shows its own error message.
B. Recheck every 30 seconds. Keeps the badge honest while the page stays open, but adds a timer and a test for it, and is not asked for.
X. Other (please specify)

[Answer]: A

## Consolidated Summary Confirmation

- `GET /api/health` answers 200 with `{"status": "ok"}` and needs no `X-User` name. The page asks for it once, when it loads.
- While the request is open the badge reads "Checking API..."; it reads "API connected" when the route answers `{"status": "ok"}`, and "API not reachable" when the request fails or no answer comes within 2 seconds (Q1 = B). The badge is not rechecked until the page is reloaded (Q2 = A).
- The page shell has the header, a skip link and the three section headings. The shared error display (shows the `detail` message of an error) is part of this Unit's shell for the later Units to use.
- This Unit has no tables, so the database module only connects (SQLite by default, or the database named by `DATABASE_URL`) and creates tables when there are any. There are no business rules about rooms or bookings yet.

Does this all look correct before I generate the artifact?

[Answer]: Looks correct
