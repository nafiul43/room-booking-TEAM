# Entities: u2-rooms

This Unit adds the first stored thing: the Room, owned by Store (components.md). The Booking entity arrives in U3. One more value, the entered name, lives in the browser only.

```yaml
entities:
  - name: Room
    owned_by: Store
    identifier: id
    attributes:
      - name: id
        logical_type: whole number
        required: true
        note: given by the database; never typed by a person
      - name: name
        logical_type: text
        required: true
        note: saved with spaces at the start and end removed; capital letters kept as typed; unique among existing rooms ignoring capitals (BR2.3)
      - name: capacity
        logical_type: whole number
        required: true
        allowed_values: "1 or more"
    references: []
values:
  - name: EnteredName
    description: The name the person types in the header (NameField). Held in the browser and sent as X-User on every request; never stored by the API.
    attributes:
      - name: value
        logical_type: text
        required: false
        note: empty until the person types one; spaces at the start and end removed
```

## Entity relationship view

```mermaid
erDiagram
  ROOM {
    int id
    text name
    int capacity
  }
```

Text fallback: one entity, Room, with id, name and capacity. It has no references yet; bookings will point at it from U3.

## Summary

One entity (Room) with three attributes, all asked for by FR1.1 and FR1.2 (name and capacity) or needed to tell rooms apart (id). One value (EnteredName) in the page. Whether removing a room deletes its row or marks it is decided in U4; this Unit only fixes that the unique-name rule counts rooms that exist now (Q3 = A).

## Sources

- components.md (domain-design): Room, owned by Store, attributes id, name, capacity
- stories.md (user-stories): US1.1, US1.2, US4.1
- contract-summary.md (contract-design): the Room shape and its open question about removed rooms
- [Q1], [Q2] and [Q3] answers in functional-design-questions.md

## Assumptions & Open Questions

None.
