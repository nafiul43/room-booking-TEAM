# Tracing Configuration

Not applicable. There is one API service and one web server on a single laptop, so a request does not cross services in a way a trace would explain: nginx hands it to the API and the API answers. There is no X-Ray, no tracing library and no cloud account, and none is added. The request lines in the API log (route and status) are enough to follow a request.

Revisit this if a second service or a slow request that the log cannot explain appears.

## Sources

- `performance-design.md` and `reliability-design.md` (nfr-design, each Unit): one API and one database file, no cross-service calls
- `monitoring-design.md` and `infrastructure-specification.md` (infrastructure-design): not produced, since Infrastructure Design was skipped
- `deployment-log.md` (deployment-execution): the two containers

## Assumptions & Open Questions

- [assumption] Request volume stays at a handful of people, so no sampling or timing is needed.
