# Design System Mapping

There is no existing design system or component library, and the team's rules forbid a CSS framework or UI kit. Everything is native HTML elements styled by one file, `src/styles.css`.

## Components to elements

| Need | Element |
|---|---|
| Buttons (primary, secondary, destructive) | `button` with classes `btn`, `btn-secondary`, `btn-danger` |
| Text, number and date inputs | `input` with a visible `label` |
| Room, start and end pickers | `select` |
| Room and booking lists | `table` |
| Confirmation | native `dialog` |
| Alerts and status | `div` with `role="alert"` or `role="status"` |
| Badge | `span` with `role="status"` |

## Tokens (CSS custom properties in `src/styles.css`)

| Token | Value | Use |
|---|---|---|
| `--space-1` to `--space-5` | 4, 8, 16, 24, 32 px | spacing scale |
| `--text` | #1f2933 | body text on white, contrast above 4.5:1 |
| `--muted` | #52606d | hints, above 4.5:1 on white |
| `--primary` | #1f5fbf | primary button, links, focus ring |
| `--danger` | #b42318 | destructive buttons, error text, above 4.5:1 on white |
| `--ok` | #1b6e3c | success text, above 4.5:1 on white |
| `--border` | #cbd2d9 | table and input borders, above 3:1 on white |
| `--radius` | 6 px | inputs and buttons |
| `--content-width` | 960 px | page container |

Type: system font stack, 16 px body, `h1` 28 px, `h2` 22 px. Breakpoint: 768 px, with a single `@media (max-width: 767px)` block.

## Sources

- team-practices.md (practices-discovery): all styles in `src/styles.css`; no CSS framework or UI kit
- interaction-spec.md in this stage

## Assumptions & Open Questions

- [assumption] The colour values are starting points; their contrast ratios are re-checked when the styles are written.
