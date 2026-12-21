# Evidence

## Inspected
- `docs/technical-environment.md`: stack, layout, Makefile commands, Rules (health route, DB-enforced no-overlap, error shape, X-User, test first), Deployment, Prohibited table.
- `docs/vision.md`: scope, stretch goals, out of scope, open questions.
- `aidlc/spaces/default/memory/org.md` and `aidlc/spaces/default/memory/phases/inception.md`: framework defaults. `team.md` and `project.md` hold no practices yet.
- Project type: greenfield (no application code), workshop scope, Minimal depth. Org defaults are treated as suggestions; technical-environment.md overrides them where it differs.

## Inferred
- Methodology tdd: from "Write the test first for every behaviour" (technical-environment.md, Rules).
- Integration branch main and changes by pull request: org.md default only; no document states a branching rule. Confirmed by the person (practices-discovery-questions.md, Q2 = A).
- Document-derived practices (test-first, walking skeleton, `make verify`, deploy and CI, code style, prohibitions): confirmed by the person with no changes (practices-discovery-questions.md, Q1 = A).
- Deployment: stated in technical-environment.md, which overrides the org.md staging and production-gate default.
- Walking skeleton: stated in technical-environment.md, Rules.
- Code style: only ruff is named; no JS formatter or linter is stated.

## Unresolved uncertainty
- No coverage floor is stated; the org.md workshop default applies (none beyond a green suite).
- Rollback procedure is not stated; left for the Operation phase.
- The vision.md open questions (business hours, booking granularity, longest booking, room removal) are product questions for requirements, not practices, and are not captured here.
