# Incident Plan

## What counts as an incident

A High finding in `alarms.md` (the page or API is down during office hours), or a Low finding that continues after the first fix (R3 and R4 in `runbooks.md`). One failed health check that clears by itself is noted, not an incident.

## Levels and response times

| Level | Example | Start work within | Aim to be fixed within |
|---|---|---|---|
| P1 | page or API down in office hours; data lost or wrong | at once | 1 hour |
| P2 | errors or queuing that continue but the page works | the same office day | the next office day |

Operation rules require a post-incident review for every P1 and P2.

## Steps

1. **Notice**: someone runs the checklist in `alarms.md` or a person reports a problem.
2. **Own it**: the person who ran the last deploy owns the incident (Q2 = B), because they know what changed. If it is not tied to a deploy, whoever noticed it owns it.
3. **Fix or roll back**: follow the runbook for the finding (`runbooks.md`); roll back with `rollback-runbook.md` if a deploy caused it.
4. **Tell the team**: after one hour without a fix, the owner tells the whole team in the team's usual chat and the team decides together what to do (`escalation-matrix.md`).
5. **Check**: run the smoke test in `cd-config.md`.
6. **Write it up**: a short review (below).

## Communication

Say what is wrong and what people should do in the team chat: for example, "Room Booker is down; do not rely on it until I post again; ETA one hour." Post again when it is fixed and, for data loss, say what date the data is back to.

## Post-incident review (every P1 and P2)

A short note in the pull request or issue that fixes it, written without blame:

- what happened and when (timeline);
- the root cause;
- what was lost, if anything;
- what will stop it happening again.

## Recovery targets

Recovery point up to one week (the weekly copy) and recovery time about 15 minutes: see `runbooks.md`.

## Sources

- `alarms.md` and `dashboards.md` (observability-setup): the findings and levels
- `runbooks.md`, `escalation-matrix.md` and `incident-response-questions.md` of this stage: Q1 = B, Q2 = B
- `reliability-design.md` and `security-design.md` (nfr-design, each Unit): the behaviours the plan responds to
- `infrastructure-specification.md` (infrastructure-design): not produced, since Infrastructure Design was skipped
- `phases/operation.md` (Operation rules): post-incident reviews for the two highest levels

## Assumptions & Open Questions

- [assumption] The two levels are enough for a tool used by one office.
- [assumption] The one hour and next-office-day aims are the plan's own and were not given in the documents.
- [open] The team's usual chat is not named in the documents.
