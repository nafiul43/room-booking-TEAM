# Units Generation Questions

Source: components.md (WebApp, Api, Store), decisions.md, stories.md (US1.1 to US5.2), mockups.md. The team's practices say the first slice is a walking skeleton (`GET /api/health` plus the "API connected" badge). Deployment (Docker Compose, CI) is the Operation phase, so it is not a Unit here. This stage only draws the Units and what depends on what; the build order is chosen in Delivery Planning.

## Q1. [Trade] How should the work be cut into Units?

Why it matters: each Unit is built, tested and approved on its own, so the cut sets how much you review at a time and what can run early.

A. Vertical slices by feature, each cutting through WebApp, Api and Store: u1-skeleton (health route, page badge, project setup; US4.2), u2-rooms (create and list rooms, the name field; US1.1, US1.2, US4.1), u3-booking (book a slot with the database no-overlap rule and the 409 message; US2.1, US2.2), u4-my-bookings (see and cancel own bookings, remove a room and cancel its future bookings; US3.1, US3.2, US1.3). Each slice works on its own page section. Cost: four reviews; a slice touches all three blocks. Easy to regroup later.
B. Two layer Units: a backend Unit (Api and Store) and a frontend Unit (WebApp). Fewer reviews, but nothing is visible on the page until the frontend Unit is done, and each Unit is large.
X. Other (please specify)

[Answer]: A

## Q2. [Trade] What happens to the optional stories (free times for a day, find a room for a group)?

Why it matters: US5.1 and US5.2 are Could Have. Every story must either belong to a Unit or be marked as deliberately not built.

A. Put them in one extra Unit, u5-free-times, that depends on u3-booking. It exists in the plan so it can be built if time allows; Delivery Planning decides whether it is in the first release.
B. Leave them out of every Unit and mark them Deferred in the traceability, with the reason "Could Have, not planned".
X. Other (please specify)

[Answer]: B

## Consolidated Summary Confirmation

- Four vertical Units, each cutting through WebApp, Api and Store (Q1 = A): u1-skeleton (US4.2), u2-rooms (US1.1, US1.2, US4.1), u3-booking (US2.1, US2.2), u4-my-bookings (US3.1, US3.2, US1.3).
- u1-skeleton is the first Unit in the DAG and the walking skeleton: health route, page badge, project setup, `make verify`. u2-rooms depends on it, u3-booking on u2-rooms, and u4-my-bookings on u3-booking (it needs bookings to list, cancel and cancel on room removal).
- US5.1 and US5.2 are in no Unit and are marked Deferred in the traceability: Could Have, not planned (Q2 = B).
- Docker Compose and CI are Operation work, not Units.

Does this all look correct before I generate the artifact?

[Answer]: Looks correct
