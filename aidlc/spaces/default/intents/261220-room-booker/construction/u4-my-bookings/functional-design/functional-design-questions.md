# Functional Design Questions: u4-my-bookings

Three choices this Unit needs from you. Each is marked [Trade] (a trade-off between good options) or [Design] (a choice that shapes what people see).

## Q1 [Trade] When a room is removed, what happens to its old bookings?

Removing a room cancels its bookings that have not ended (FR1.3) and keeps the ones that have ended as history (AC1.3.1). The database today refuses to delete a room that has any booking, so the Unit must pick one way.

A. Mark the room as removed. It disappears from the room list and from booking, but its row stays, so old bookings keep the room's name. Its name becomes free for a new room (your earlier choice for rooms). (Recommended)
B. Delete the room and every booking it ever had. Simplest, but last week's bookings are lost, which contradicts AC1.3.1.
C. Delete the room, and copy the room's name onto each old booking first, so history survives without the room row.
X. Other (please specify)

[Answer]: A

## Q2 [Design] Which bookings does "My bookings" show?

A. Only bookings that have not ended yet, each with a Cancel button. Short and focused on what you can act on. (Recommended)
B. All of your bookings, newest first; ended ones have no Cancel button and are marked as past.
X. Other (please specify)

[Answer]: A

## Q3 [Design] Is "sam" the same person as "Sam"?

Bookings are listed and cancelled by the name in the X-User header.

A. Yes: ignore capitals and spaces at the edges, the same way room names work. "sam " sees Sam's bookings and can cancel them. (Recommended)
B. No: the name must match exactly, letter for letter.
X. Other (please specify)

[Answer]: A
