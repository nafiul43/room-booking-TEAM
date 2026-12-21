# NFR Requirements Questions: u2-rooms

Source: requirements.md (NFR1 to NFR6), docs/technical-environment.md and the Functional Design of this Unit. The stack, `make verify`, the JSON error shape, the `/api` prefix and the `DATABASE_URL` rule are settled, and no speed, load or availability target is set for the product (u1-skeleton recorded none). What this Unit adds is the first input that people type into the API, and nothing yet says how large a room name or a capacity may be.

## Q1. [Trade] Should the API limit how long a room name and how large a capacity can be?

Why it matters: without a limit, one request can save a name of a million characters or a capacity too large for the database, which would break the list page or answer with a server error instead of a clear message. The vision says rooms hold 2 to 20 people but sets no hard limit.

A. Yes, set generous limits: a name of at most 100 characters and a capacity of at most 1000. Anything larger is refused with 400 and a clear message. Protects the page and the database, and costs one more check and test per field.
B. No limits beyond what the earlier rules say (a name is not blank, a capacity is a whole number of at least 1). Fewer rules, but a huge value can reach the database and the page.
X. Other (please specify)

[Answer]: B
