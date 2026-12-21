# Escalation Matrix

No person, phone number or address is named in the documents, so none is invented here. The matrix names roles; the team fills in names where marked.

| Step | Who | When | How they are reached |
|---|---|---|---|
| 1 | The owner: the person who ran the last deploy (or whoever noticed, if no deploy is involved) | at once | already at the laptop; name: ______ (fill in) |
| 2 | The whole team on the mob laptop | after one hour without a fix, or at once for data loss | the team's usual chat; channel: ______ (fill in) |
| 3 | The team decides together | after step 2 | in the same chat or in person; the decision is written in the post-incident note |

## There is no further level

Room Booker is an internal tool run on one laptop with no cloud account, vendor or support contract, so there is nothing above the team to call. If the laptop itself is lost, the data is only as recent as the last weekly copy that was kept elsewhere (`runbooks.md`, R6).

## Sources

- `incident-plan.md` and `runbooks.md` of this stage: the levels and the steps
- `alarms.md` and `dashboards.md` (observability-setup): what triggers an incident
- `infrastructure-specification.md` (infrastructure-design): not produced, since Infrastructure Design was skipped
- `reliability-design.md` and `security-design.md` (nfr-design, each Unit)
- `incident-response-questions.md` of this stage: Q2 = B

## Assumptions & Open Questions

- [open] Names and the chat channel are blank and need the team to fill them in; the Operation rule asks for contact information.
- [assumption] The team has a usual chat.
