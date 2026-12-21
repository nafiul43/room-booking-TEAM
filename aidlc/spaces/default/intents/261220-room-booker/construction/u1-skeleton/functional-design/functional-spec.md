# Functional Spec: u1-skeleton

Stories implemented here: US4.2 (See that the API is connected), with AC4.2.1 and AC4.2.2. The Unit also sets up the page shell and shared error display that later Units use.

## Workflow: show the API badge

1. The person opens the page. The page shows the header, a skip link, the three section headings and the badge reading "Checking API..." (BR1.4).
2. The page sends one `GET /api/health` request through the Vite dev proxy.
3. If the answer is 200 with `{"status": "ok"}` within 2 seconds, the badge reads "API connected" (BR1.2, AC4.2.1).
4. If the request fails, is refused, takes over 2 seconds, or the answer is anything else, the badge reads "API not reachable" (BR1.3, AC4.2.2).
5. The badge is not checked again until the page is reloaded (BR1.4).

## State machine: BadgeState

| From | Event | To |
|---|---|---|
| (page load) | page starts | checking |
| checking | answer 200 with status "ok" within 2 seconds | connected |
| checking | failure, refusal, wrong answer or 2 seconds pass | not-reachable |
| connected, not-reachable | reload | checking |

## Workflow: the API answers a health request

1. A request arrives at `GET /api/health`, with or without an `X-User` header.
2. The API answers 200 `{"status": "ok"}` (BR1.1). No database access is needed.

## Shared error display

The page has one place that shows the `detail` message of an error (BR1.5). This Unit builds the shell for it with a test using a made-up error; U2 and later Units use it for real errors. The 409 "already booked" message arrives in U3.

## Page shell

Header with the title, the name field's place (the field itself is built in U2), the badge, a "Skip to content" link as the first focusable element, one `h1`, and `h2` headings for Rooms, Book a room and My bookings with their sections empty (mockups.md). All styles are in `src/styles.css`.

## Entity relationship view

No entities (see entities.md).

```mermaid
graph LR
  Page[WebApp page] -->|GET /api/health| Api
  Api -->|no query| Api
```

Text fallback: the page calls the health route; the API answers without touching the database.

## Rules summary (derived from rules.md)

BR1.1 health answers ok; BR1.2 and BR1.3 badge connected or not reachable; BR1.4 checking text and a single check; BR1.5 error shape and prefix.

## Walking skeleton check

The skeleton is proven by `make verify`: ruff, backend tests (health route), frontend tests (badge states with the fetch faked), and the frontend build. The demo is starting both and seeing "API connected", then stopping the API and reloading to see "API not reachable".

## Sources

- stories.md (user-stories): US4.2, AC4.2.1, AC4.2.2
- unit-of-work.md and unit-of-work-story-map.md (units-generation): U1
- contract-summary.md (contract-design): `GET /api/health`
- mockups.md and interaction-spec.md (refined-mockups): header, ApiBadge, page shell
- [Q1] and [Q2] answers in functional-design-questions.md

## Assumptions & Open Questions

None.
