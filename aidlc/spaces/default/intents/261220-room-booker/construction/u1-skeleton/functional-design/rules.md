# Rules: u1-skeleton

```yaml
rules:
  - id: BR1.1
    statement: The health route answers 200 with {"status": "ok"} and needs no X-User name.
    category: policy
    applies_to: GET /api/health
    trigger: a request to GET /api/health
    logic: IF the API is running THEN answer 200 with {"status": "ok"}, whatever headers the request carries.
    violation: not applicable; if the API is not running there is no answer, which the page treats as not reachable (BR1.3).
    source: FR4.6
  - id: BR1.2
    statement: The badge reads "API connected" when the health route answers {"status": "ok"}.
    category: policy
    applies_to: BadgeState
    trigger: the page loads and the health request finishes
    logic: IF the answer is 200 with status "ok" THEN set the badge to connected and show "API connected".
    violation: any other answer is treated as not reachable (BR1.3).
    source: FR4.6
  - id: BR1.3
    statement: The badge reads "API not reachable" when the health request fails or takes longer than 2 seconds.
    category: policy
    applies_to: BadgeState
    trigger: the page loads and the health request fails, is refused, or has no answer after 2 seconds
    logic: IF the request fails OR no answer arrives within 2 seconds OR the answer is not 200 with status "ok" THEN set the badge to not-reachable and show "API not reachable".
    violation: not applicable.
    source: FR4.6
  - id: BR1.4
    statement: While the health request is open the badge reads "Checking API...", and the page asks for health once per page load.
    category: policy
    applies_to: BadgeState
    trigger: the page loads
    logic: IF the page has just loaded THEN set the badge to checking, send one health request, and do not repeat it until the page is reloaded.
    violation: not applicable.
    source: FR4.6
  - id: BR1.5
    statement: Every error the API sends is the JSON {"detail": "<message>"} and every route starts with /api; the page's shared error display shows the detail message.
    category: constraint
    applies_to: Api, WebApp
    trigger: any error answer or any route added
    logic: IF the API refuses a request THEN the body is {"detail": "<message>"} and the page shows that message to the person.
    violation: a route without the /api prefix or an error not in this shape fails its test.
    source: NFR2
```

## Rules summary

| Rule | What it says | Applies to |
|---|---|---|
| BR1.1 | Health answers 200 {"status": "ok"}, no name needed | Api |
| BR1.2 | Badge reads "API connected" on a good answer | WebApp |
| BR1.3 | Badge reads "API not reachable" on failure or after 2 seconds | WebApp |
| BR1.4 | Badge reads "Checking API..." while waiting; one check per load | WebApp |
| BR1.5 | Errors are {"detail": ...}, routes start with /api, the page shows detail | Api, WebApp |

## Sources

- requirements.md (requirements-analysis): FR4.6, NFR2
- stories.md (user-stories): US4.2 with AC4.2.1 and AC4.2.2
- [Q1] and [Q2] answers in functional-design-questions.md

## Assumptions & Open Questions

None.
