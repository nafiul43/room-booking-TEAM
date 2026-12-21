# NFR Design Questions: u1-skeleton

Source: the NFR Requirements of this Unit (NFR2.1 errors are `{"detail": "<message>"}` with no internals; NFR2.4 the server's request log stays on), functional-spec.md and contract-summary.md. Most of this stage is settled by the stack and the requirements: one process, no caching, no retries, no circuit breakers, and no tracing, because nothing here calls another service and no target asks for them. One design point needs your call, because the API framework's default errors are not in our JSON shape: an unexpected crash would otherwise answer plain text, and a bad request would answer a list instead of a message. The design will add handlers so every error is `{"detail": "<message>"}`, with a bad request turned into one readable sentence.

## Q1. [Trade] What should a person see when the API hits an unexpected error?

Why it matters: NFR2.1 says no stack trace, file path or database text reaches the page, and the page shows the `detail` message as it is.

A. A fixed sentence, "Something went wrong on the server. Please try again.", with the real error written to the server log only. Simple and safe; to find the cause someone reads the log.
B. The same sentence plus a short reference code (for example "Reference: 7f3a2c") that is also written next to the real error in the log. A person can quote the code to find the cause quickly; a little more to build and test.
X. Other (please specify)

[Answer]: A

## Consolidated Summary Confirmation

- An unexpected error answers 500 with `{"detail": "Something went wrong on the server. Please try again."}`; the real error is written to the server log only (Q1 = A). A bad request that the framework rejects is turned into one readable sentence in the same `{"detail": ...}` shape, never a list.
- Kept simple on purpose: one process, no caching, no retries, no circuit breakers, no tracing, no metrics system. The health route does no database work. The server's own request log stays on.
- The page shows "API not reachable" after 2 seconds, checks health once per load, and the database comes from `DATABASE_URL` with SQLite by default. No credentials in code.
- One logical component view: WebApp, Api and Store inside one process on one machine, so the failure domain is the whole app.

Does this all look correct before I generate the artifact?

[Answer]: Looks correct
