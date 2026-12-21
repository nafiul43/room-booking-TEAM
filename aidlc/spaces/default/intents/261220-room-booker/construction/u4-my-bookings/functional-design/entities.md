# Entities: u4-my-bookings

This Unit adds no table. It changes Room by one attribute (so a room can be removed while old bookings keep its name) and reads Booking.

```yaml
entities:
  - name: Room
    owned_by: Store
    identifier: id
    attributes:
      - name: removed_at
        logical_type: local time text
        required: false
        note: empty while the room is in use; set to the office time of the removal. A removed room is hidden and cannot be booked, but its row stays so old bookings keep its name. New in this Unit.
    constraint: the unique room name rule (ignoring capitals, from u2-rooms) now applies only to rooms whose removed_at is empty, so a removed room's name is free again.
  - name: Booking
    owned_by: Store
    identifier: id
    note: unchanged from u3-booking. Cancelling deletes the row (its half-hour slot rows go with it by the cascade). Removing a room deletes its bookings that have not ended; ended ones stay.
values:
  - name: MyBooking
    description: One item of the My bookings list (id, room_id, room_name, user_name, start, end). Read from Booking joined to Room; never stored.
  - name: UpcomingCount
    description: The number of bookings of a room that have not ended, all people together. Added to each room in the list; never stored.
```

## Entity relationship view

```mermaid
erDiagram
  ROOM ||--o{ BOOKING : "is booked by"
  ROOM {
    int id
    text name
    int capacity
    text removed_at
  }
  BOOKING {
    int id
    int room_id
    text user_name
    text start
    text end
  }
```

Text fallback: a room has many bookings; a room may be marked removed, which keeps it for history only.

## Summary

One new attribute, `removed_at` on Room, chosen by the person (Q1 = A). Booking and BookingSlot are as u3-booking built them. Two read-only values (MyBooking, UpcomingCount) exist only in answers.

## Sources

- entities.md of u2-rooms and u3-booking: Room, Booking, BookingSlot
- components.md (domain-design): Store owns Room and Booking
- contract-summary.md (contract-design): the Booking shape and `upcoming_bookings`
- [Q1] answer in functional-design-questions.md

## Assumptions & Open Questions

- [assumption] `removed_at` is a local time text like other times; only whether it is empty matters to the rules.
