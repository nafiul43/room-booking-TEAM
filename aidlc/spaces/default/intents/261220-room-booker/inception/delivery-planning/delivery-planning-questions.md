# Delivery Planning Questions

Source: unit-of-work.md, unit-of-work-dependency.md, contract-summary.md and the team's practices. The four Units form a single chain (u1-skeleton, then u2-rooms, u3-booking, u4-my-bookings), so only one build order is allowed and nothing can be built at the same time. The team's practices already say the first slice is a walking skeleton (the smallest end-to-end slice that proves the whole thing hangs together), which is u1-skeleton. Nobody outside the team holds anything up: no outside APIs, data, approvals or hand-offs, and Docker and CI are Operation work. This stage records the plan and the reasons for it. Each Bolt is one build pass over a piece of the work, ending in something that runs.

## Q1. [Trade] How big should one Bolt be?

Why it matters: each Bolt ends with a check you can see running, and each is reviewed as it finishes.

A. One Bolt per Unit: four Bolts, each ending in a working piece of the page (health badge; rooms; booking; my bookings and remove). Small, quick to review, and problems show up early. Cost: four review stops.
B. Two Bolts: u1-skeleton and u2-rooms together, then u3-booking and u4-my-bookings together. Fewer stops, but each Bolt is larger and a problem in u3 holds back u4's review.
X. Other (please specify)

[Answer]: A

## Q2. [Trade] What worries you most about this build, so we plan to prove it early?

Why it matters: it picks the confidence hypothesis, the thing each Bolt's result should prove, and what the rationale stresses.

A. The no-overlap rule holding in the database on both SQLite and PostgreSQL, even for two requests at the same moment. It sits in u3-booking, the third Bolt, because bookings need rooms first; the plan makes sure its test is written first and runs on both databases.
B. The time rules and page behaviour (half hours, weekdays, clear messages), which are many small checks spread over u3 and u4.
C. Nothing in particular.
X. Other (please specify)

[Answer]: A

## Consolidated Summary Confirmation

- Four Bolts, one per Unit, in the only order the dependency chain allows: Bolt 1 u1-skeleton (the walking skeleton, with the demo that the page shows "API connected"), Bolt 2 u2-rooms, Bolt 3 u3-booking, Bolt 4 u4-my-bookings (Q1 = A). No Bolts can run at the same time.
- The biggest worry is the no-overlap rule on SQLite and PostgreSQL (Q2 = A). It is proven in Bolt 3: its failing test comes first, it must reject an overlapping insert in the database itself, and it must hold for two simultaneous requests.
- Every Bolt is built by the developer agent working with the team; no outside dependencies exist. Docker Compose and CI are Operation work, not Bolts.
- Before Construction starts, I check that every Inception traceability file has no gaps and write the result to the verification folder. I will also ask you to approve `make verify` as the command that checks each finished Unit.

Does this all look correct before I generate the artifact?

[Answer]: Looks correct
