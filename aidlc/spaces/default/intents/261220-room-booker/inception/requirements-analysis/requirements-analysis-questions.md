# Requirements Analysis Questions

Source: docs/vision.md lists four open questions owned by you as facilitator. Your technical-environment notes already settle the stack, the no-overlap rule enforced by the database, times as local office time without a time zone, and the `X-User` header, so those are not asked again.

## Q1. [Product] What are the business hours when rooms can be booked?

Why it matters: a booking outside these hours is rejected, so this decides a validation rule and its error message.

A. 08:00 to 18:00, Monday to Friday
B. 09:00 to 17:00, Monday to Friday
C. Any time, every day (no business-hours rule)
X. Other (please specify)

[Answer]: A

## Q2. [Product] Can a booking start on the half hour, or the quarter hour?

Why it matters: this sets the smallest step a start or end time may move by, and the validation rule behind it.

A. On the hour or half hour (for example 09:00 or 09:30)
B. On the quarter hour (for example 09:00, 09:15, 09:30 or 09:45)
C. On the hour only
X. Other (please specify)

[Answer]: A

## Q3. [Product] What is the longest allowed booking?

Why it matters: without a limit one person can hold a room for a whole day, and the limit is a rule the page must explain when it is broken.

A. 2 hours
B. 4 hours
C. No limit beyond the business hours of a single day
X. Other (please specify)

[Answer]: C

## Q4. [Product] What happens to bookings when a room is removed?

Why it matters: the scope lists creating and listing rooms only, so this decides whether removing a room is part of this iteration at all.

A. There is no remove function this iteration, so the question does not arise
B. A room cannot be removed while it has future bookings
C. Removing a room also cancels its future bookings
X. Other (please specify)

[Answer]: C

## Consolidated Summary Confirmation

Does this all look correct before I generate the artifact?

- Looks correct
- Request changes

[Answer]: Looks correct
