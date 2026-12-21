# Entities: u3-booking

This Unit adds the Booking entity, owned by Store (components.md), and, because the person chose half-hour slot rows for the no-overlap rule (Q1 = A), a small second entity that holds the half-hour slots a booking covers.

```yaml
entities:
  - name: Booking
    owned_by: Store
    identifier: id
    attributes:
      - name: id
        logical_type: whole number
        required: true
        note: given by the database
      - name: room_id
        logical_type: whole number
        required: true
        note: the room that is booked
      - name: user_name
        logical_type: text
        required: true
        note: the name from the X-User header, trimmed
      - name: start
        logical_type: local time text
        required: true
        note: ISO 8601 without a time zone, on the hour or half hour, for example 2026-12-21T10:00
      - name: end
        logical_type: local time text
        required: true
        note: same format and same day as start, after start
    references:
      - entity: Room
        owned_by: Store
        relationship: each Booking is for one Room
  - name: BookingSlot
    owned_by: Store
    identifier: room_id and slot_start together
    attributes:
      - name: room_id
        logical_type: whole number
        required: true
      - name: slot_start
        logical_type: local time text
        required: true
        note: the start of one half-hour the booking covers, for example 2026-12-21T10:30
      - name: booking_id
        logical_type: whole number
        required: true
        note: the booking that holds this half-hour
    references:
      - entity: Booking
        owned_by: Store
        relationship: each BookingSlot belongs to one Booking; a Booking has one BookingSlot for every half-hour it covers
    constraint: the pair (room_id, slot_start) is unique, so a half-hour of a room can be held by only one booking. This is the database rule that refuses an overlap (BR3.8).
values:
  - name: BookingChoice
    description: What the person picks on the page before booking (room, date, start, end). Held in the page only, never stored.
```

## Entity relationship view

```mermaid
erDiagram
  ROOM ||--o{ BOOKING : "is booked by"
  BOOKING ||--|{ BOOKING_SLOT : "holds"
  ROOM ||--o{ BOOKING_SLOT : "has half-hours held"
  BOOKING {
    int id
    int room_id
    text user_name
    text start
    text end
  }
  BOOKING_SLOT {
    int room_id
    text slot_start
    int booking_id
  }
```

Text fallback: a room has many bookings; a booking holds one slot row per half-hour it covers; no two slot rows share the same room and half-hour.

## Summary

Two new entities. Booking has the five attributes components.md names. BookingSlot is not named upstream: it exists only because the person chose slot rows for the no-overlap rule (Q1 = A); it has three attributes and one unique pair. A booking and its slot rows are saved together or not at all. The slot rows of a cancelled or removed booking go with the booking by a cascade (BR3.12), so U4 only deletes the booking row.

## Sources

- components.md (domain-design): Booking owned by Store, attributes id, room_id, user_name, start, end
- stories.md (user-stories): US2.1, US2.2
- contract-summary.md (contract-design): the Booking shape
- entities.md of u2-rooms: Room
- [Q1] answer in functional-design-questions.md

## Assumptions & Open Questions

- [assumption] BookingSlot (room_id, slot_start, booking_id) is a data-model element no requirement names; it follows from the person's choice Q1 = A and is shown here so the code plan and its approval name it.
