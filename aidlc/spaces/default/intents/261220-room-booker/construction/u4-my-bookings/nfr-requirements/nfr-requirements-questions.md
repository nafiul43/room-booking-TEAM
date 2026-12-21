# NFR Requirements Questions: u4-my-bookings

One choice for you. It is marked [Trade] because both answers are reasonable.

## Q1 [Trade] Should the server leave a trace when a booking is cancelled or a room is removed?

There is no sign-in, so a booking can be cancelled by anyone who types the owner's name. A trace lets the team see afterwards what happened.

A. Write one log line for each cancel and each room removal, with the ids and the time only (no names). The team can see it in the server output. (Recommended)
B. Write nothing. Keep the logs for errors only, as now.
X. Other (please specify)

[Answer]: A
