# NFR Design Questions: u2-rooms

Source: the NFR requirements of this Unit (NFR2.5 to NFR2.7, NFR4.8, NFR4.10, NFR6.4, NFR6.5), the functional design (BR2.1 to BR2.8) and the design of u1-skeleton (fixed 500 sentence, `DATABASE_URL`, SQLite by default). Most patterns follow from those: parameterised SQL, a unique index on the lower-cased name, the API looking first and the database as final guard, an unpaged list. One point is open: this Unit adds the first table, and nothing yet says when it is created.

## Q1. [Design] When should the Room table be created?

Why it matters: NFR6.3 says a fresh checkout starts with no setup. A table that does not exist yet would make the first request fail, and people would need an extra step to fix it.

A. When the API starts, if the table is missing: `make backend` just works on a fresh checkout, and a restart never loses data because the step only creates what is absent. The start-up code has to be safe to run every time.
B. By a separate setup command that people run once (for example a `make` step). Keeps start-up simple, but a forgotten step gives a confusing error and the deploy needs the step too.
X. Other (please specify)

[Answer]: A
