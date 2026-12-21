# Accessibility Checklist

Target: WCAG 2.1 AA. Each item is checked at Construction by a test or a manual pass.

## Perceivable

- [ ] Every input has a visible `label` above it; placeholders are never the only label.
- [ ] Text contrast is at least 4.5:1 and input borders and focus rings at least 3:1 (tokens in design-system-mapping.md).
- [ ] The API badge, errors and success messages use text plus an icon, never colour alone.
- [ ] The page sets `lang="en"` and has one `h1` with `h2` sections in order.

## Operable

- [ ] Everything works by keyboard: Tab order follows the page (name, rooms, booking, my bookings).
- [ ] Every control shows a visible focus outline of at least 2 px; `outline: none` is never used without a replacement.
- [ ] A "Skip to content" link is the first focusable element.
- [ ] Dialogs trap focus, close on Escape, and return focus to the button that opened them.
- [ ] Touch targets are at least 44 by 44 px.
- [ ] Animations are under 300 ms and respect `prefers-reduced-motion`.

## Understandable

- [ ] Errors say what went wrong and what to do, using the server's `detail` message, and name the field when there is one.
- [ ] A 409 says clearly that the room is already booked.
- [ ] Nothing changes context on focus or input; booking happens only on pressing Book.
- [ ] Destructive actions (remove room, cancel booking) ask for confirmation and say what will happen.

## Robust

- [ ] Native elements are used (`button`, `select`, `table`, `dialog`); ARIA only for status and alerts and for button names.
- [ ] Alerts use `role="alert"`; status text and the badge use `role="status"` so screen readers announce changes.
- [ ] IDs are unique; tables use `th scope`.

## Test approach

Vitest and Testing Library queries by role and label double as the accessibility check for labels and roles. Keyboard and zoom (200%) are checked by hand once before the demo.

## Sources

- accessibility-wcag.md (design knowledge)
- interaction-spec.md and mockups.md in this stage

## Assumptions & Open Questions

None.
