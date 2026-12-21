# User Stories Assessment

## Decision

Execute.

## Rationale

Room Booker is a user-facing web product with several distinct user actions (managing rooms, booking, cancelling, seeing your own bookings) and non-trivial business rules (no double-booking, business hours, time steps). Stories give each action a testable Given/When/Then description that the design and build stages can trace back to requirements. [docs/vision.md] [requirements.md]

## Factors considered

- Project type: new web application (greenfield). [scope]
- User-facing scope: four web pages plus a health badge. [requirements.md, FR4]
- Personas: one persona, "Staff member", by the person's answer. [Q1]
- Complexity signals: concurrent booking must never double-book; business hours and time-step validation. [requirements.md, FR2, NFR1]

## Where stories add the most value

- Booking and the "room is already booked" message (the core promise).
- The business-hours and half-hour rules, which have many small edge cases.
- Cancelling and removing, where one action changes another person's view of a room.

## Sources

- [Q1] [Q2] answers in `user-stories-questions.md`
- requirements.md (requirements-analysis)
- team-practices.md (practices-discovery)
