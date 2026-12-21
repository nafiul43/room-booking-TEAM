# NFR Design Questions: u4-my-bookings

Source: the NFR requirements of this Unit (NFR1.7, NFR1.8, NFR1.10, NFR6.7) and the functional design (BR4.5 to BR4.7, BR4.11). One point is open: how the start-up upgrade swaps the room name index for the one that skips removed rooms.

## Q1. [Design] How should the start-up upgrade replace the room name unique index?

Why it matters: the index decides whether a removed room's name can be used again. A half-done swap would leave rooms with no name guard at all, or a guard that still blocks reuse.

A. At start, look up the current index in SQLite's own catalogue. When it is the old kind, drop it and create the new one inside one write turn (all or nothing). When it is already the new kind, do nothing. Safe to run twice, and a crash mid-way leaves the old index.
B. Drop and re-create the index on every start without looking. Simpler, but every start briefly has no guard, and a start while another process writes could let a duplicate name in.
X. Other (please specify)

[Answer]: A
