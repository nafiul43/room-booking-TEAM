# Quality Gates

## Gate before merge

| Gate | Enforced by | Blocks the merge |
|---|---|---|
| Lint clean | `ruff check backend`, inside `make verify` | yes |
| Backend tests pass | `pytest backend/tests`, inside `make verify` | yes |
| Frontend tests pass | `vitest --run`, inside `make verify` | yes |
| Frontend builds | `vite build`, inside `make verify` | yes |

These are exactly the commands Build and Test recorded in `build-instructions.md` and ran green (69 backend passed, 1 skipped; 44 frontend passed).

Making the `verify` job a required check on `main` is a setting in the GitHub repository, not a file; it is for the team to switch on after the first push.

## Not gated

- Coverage: no floor is set in this scope.
- PostgreSQL: the overlap test is skipped in CI because no PostgreSQL service is started (Q1 = B).
- Security scanning and image building: not part of this scope's CI yet.

## Construction to Operation boundary check

Verdict recorded in `verification/phase-check-construction.md`: all four Units built and tested, but the cross-unit gate has one open criterion, AC2.2.4 on PostgreSQL. The person chose to carry it to Operation as an accepted gap.

## Sources

- `build-and-test-summary.md`, `test-results.md` and `cross-unit-traceability.md` (build-and-test)
- `code-summary.md` of each Unit (code-generation)
- `ci-config.md` and `ci-pipeline-questions.md` of this stage

## Assumptions & Open Questions

- [accepted] AC2.2.4 on PostgreSQL stays unproven; the person chose "make verify only" (Q1 = B).
- [open] Nothing marks `verify` as required until someone sets it in the repository.
