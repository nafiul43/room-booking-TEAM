# Project-Level Rules

> Project-specific specialisation and corrections. Loaded after `org.md` and
> `team.md` as strict-additive guidance.
> Populated by practices-discovery and the self-learning loop.
>
> Use sparingly: most teams don't need a project layer. Reach for it
> only when this specific project needs stable, durable guidance beyond the
> team practice (for example, package-specific release checks or an additional
> regression suite for a legacy component).

## Way of Working

<!-- Project-specific specialisation. Example: -->
<!-- This monorepo requires package-scoped branch names and a package owner -->
<!-- review in addition to the team's normal merge policy. -->
<!-- A project that merges into another branch than team.md names says so on its own line, read before team.md's: -->
<!-- - **Integration branch**: develop -->

## Walking Skeleton

<!-- Project-specific specialisation. Example: -->
<!-- The walking skeleton must exercise the legacy service adapter as well -->
<!-- as the new service boundary. -->

## Testing Posture

<!-- Project-specific specialisation. -->

## Guard Policy

<!-- Project-specific. Mode: strict, relaxed, or off. Strict here holds for every intent, whatever one person asks in chat; relaxed or off here applies to every intent whose policy came from its scope, unless the person sets another; changing this line changes it. A section under the retired Change Control heading, written by an earlier release, is still read. -->

## Deployment

<!-- Project-specific specialisation. -->

## Code Style

<!-- Project-specific specialisation. -->

## Tech Stack

<!-- Technology choices locked for this project. -->

## Decided

<!-- Decisions made in earlier stages that should not be re-asked. -->
<!-- Format: DECIDED: [decision] (Stage [slug], [date]) -->

## Scope Overrides

<!-- Custom scope rules for this project. -->

## Forbidden

<!-- Populated by practices-discovery affirmation gate. -->
<!-- Format: - NEVER [behavior] (affirmed [date]) -->
<!-- Example: - NEVER throw exceptions across service layer boundaries (affirmed 2026-05-17) -->

- NEVER change an existing assertion to make a test pass. (affirmed 2026-12-20)

- NEVER use `requests`; use httpx. (affirmed 2026-12-20)

- NEVER use an ORM for the booking rule. (affirmed 2026-12-20)

- NEVER use a CSS framework or UI kit. (affirmed 2026-12-20)

- NEVER use TypeScript. (affirmed 2026-12-20)

- NEVER use Docker for local development; use it only for the deploy. (affirmed 2026-12-20)

## Mandated

<!-- Populated by practices-discovery affirmation gate. -->
<!-- Format: - ALWAYS [behavior] (affirmed [date]) -->
<!-- Example: - ALWAYS use Result<T,E> for fallible operations in service layer (affirmed 2026-05-17) -->

- ALWAYS write the test first for every behaviour. (affirmed 2026-12-20)

- ALWAYS enforce the no-overlap booking rule in the database, on both SQLite and PostgreSQL, not only in a Python check before insert. (affirmed 2026-12-20)

- ALWAYS return API errors as JSON `{"detail": "<message>"}`. (affirmed 2026-12-20)

- ALWAYS start every API route with `/api`. (affirmed 2026-12-20)

- ALWAYS show the `detail` message to the user in the frontend, with a 409 saying clearly that the room is already booked. (affirmed 2026-12-20)

- ALWAYS use httpx as the HTTP client. (affirmed 2026-12-20)

- ALWAYS write times as local office time, ISO 8601 strings without a time zone. (affirmed 2026-12-20)

- ALWAYS read the user's name from the `X-User` request header. (affirmed 2026-12-20)

- ALWAYS use plain SQL with a constraint for the booking rule, and keep database access in `roombooker/db.py`. (affirmed 2026-12-20)

- ALWAYS keep all styles in `src/styles.css`. (affirmed 2026-12-20)

## Corrections

<!-- Project-specific corrections from human feedback. -->
<!-- Format: NEVER/ALWAYS [behavior] (learned [date]) -->
