# Unit Dependencies

```yaml
units:
  - name: u1-skeleton
    kind: service
    depends_on: []
  - name: u2-rooms
    kind: service
    depends_on: [u1-skeleton]
  - name: u3-booking
    kind: service
    depends_on: [u2-rooms]
  - name: u4-my-bookings
    kind: service
    depends_on: [u3-booking]
```

## Dependency DAG

```mermaid
graph LR
  u1-skeleton --> u2-rooms
  u2-rooms --> u3-booking
  u3-booking --> u4-my-bookings
```

Text fallback: u2-rooms depends on u1-skeleton; u3-booking depends on u2-rooms; u4-my-bookings depends on u3-booking. The graph has no cycle.

## Why each edge

- u2-rooms needs u1-skeleton: the project setup, the page shell, the database module and the error shape.
- u3-booking needs u2-rooms: a booking is for a room, and the booking form lists rooms.
- u4-my-bookings needs u3-booking: it lists and cancels bookings, and removing a room cancels its bookings.

## Integration points

- WebApp to Api: HTTP routes under `/api` with the `X-User` header and `{"detail": "<message>"}` errors, extended by each Unit.
- Api to Store: Python calls in `roombooker/db.py`, extended by each Unit.
- Shared data: the Room table (U2) is referenced by the Booking table (U3).

## Parallel development

There is none: the DAG is a single chain, so only one valid order exists. This stage records topology only; the build order and the economic path are chosen in Delivery Planning.

## Walking skeleton

u1-skeleton is the first Unit in the DAG and the integrated slice. It runs without later Units: the page loads, calls `GET /api/health` through the Vite proxy, and shows "API connected"; `make verify` runs the backend and frontend tests and the build.

## Sources

- components.md (domain-design): depends_on graph WebApp, Api, Store
- unit-of-work.md in this stage
- team-practices.md (practices-discovery): walking skeleton

## Assumptions & Open Questions

None.
