# Contract Design Questions

Source: unit-of-work.md, unit-of-work-dependency.md, components.md, requirements.md, and the team's rules (every route starts with `/api`, errors are `{"detail": "<message>"}`, the name comes from the `X-User` header, times are local ISO 8601 strings with no time zone). There is one boundary that needs a formal contract: WebApp calls Api over HTTP, built a slice at a time across U1 to U4. It is not consumed outside the system. The Api to Store boundary is a Python module inside one process, so its functions are settled in Functional Design. Contract ownership is settled by default: Api owns the spec, WebApp is its only consumer.

## Q1. [Trade] Should the routes carry a version, such as `/api/v1/rooms`?

Why it matters: it decides whether a later breaking change needs a new path or can simply change in step with the page.

A. No version. The page and the API ship together from one repository and one deploy, so a breaking change updates both in the same pull request. Simplest; adding a version later means renaming routes.
B. Start with `/api/v1`. Costs a longer path in every test and route now, and buys nothing while there is one consumer.
X. Other (please specify)

[Answer]: B

## Q2. [Trade] How does the page ask for "my bookings"?

Why it matters: the name comes from the `X-User` header, and the route shape fixes what U3 and U4 build and test.

A. `GET /api/bookings` returns the bookings of the name in `X-User`; there is no way to ask for another person's. Cancel is `DELETE /api/bookings/{id}`. One route, no way to leak other people's bookings.
B. `GET /api/bookings?user=<name>` takes the name as a query parameter. Lets the page ask about anyone, which the requirements do not need.
X. Other (please specify)

[Answer]: A

## Consolidated Summary Confirmation

- One contract: WebApp (consumer) to Api (provider and owner), synchronous REST over HTTP with JSON, not consumed outside the system. Api to Store is an in-process Python boundary settled in Functional Design.
- Routes start with `/api/v1` (Q1 = B), for example `/api/v1/rooms` and `/api/v1/bookings`. The health route stays `GET /api/health`, unversioned, because the team's technical environment names it that way for the walking skeleton. Every route still starts with `/api`.
- "My bookings" is `GET /api/v1/bookings`, returning only the bookings of the name in `X-User`; cancel is `DELETE /api/v1/bookings/{id}` (Q2 = A). There is no way to ask for another person's bookings.
- Errors are `{"detail": "<message>"}` with 400 or 422 for bad input, 404 for not found, 403 for cancelling someone else's booking, 409 for an overlap. Times are local ISO 8601 strings with no time zone. Additive changes are safe (the page ignores unknown fields); a breaking change is agreed in a pull request and moves to `/api/v2`.

Does this all look correct before I generate the artifact?

[Answer]: Looks correct
