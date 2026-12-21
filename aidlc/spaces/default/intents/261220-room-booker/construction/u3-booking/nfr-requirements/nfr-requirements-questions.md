# NFR Requirements Questions: u3-booking

Source: requirements.md (NFR1 to NFR6), the Functional Design of this Unit (BR3.1 to BR3.12) and the answers of the earlier Units (no speed, load or availability targets; no limits on typed input beyond the stated rules). This Unit is where two people can book at the same moment, and SQLite lets only one writer in at a time. The documents give no number for how long a booking may wait when another is being saved, so this is the one open point.

## Q1. [Trade] How long should a booking wait when another booking is being saved at that moment, and what should happen if it still cannot go in?

Why it matters: with SQLite a second booking arriving during a write waits for the first. Without a limit it could hang the page; with no wait at all, two people booking at once would often see a failure although nothing is wrong.

A. Wait up to 5 seconds, then answer 503 with "The system is busy. Please try again." in the usual `{"detail": ...}` shape. People get a clear, honest message, and the page shows it like any other. This adds one answer code (503) to the contract's booking route, which the contract allows as an additive change.
B. Wait up to 5 seconds, then treat it as an unexpected error: the fixed 500 sentence "Something went wrong on the server. Please try again." Nothing added to the contract, but the message says nothing about being busy.
X. Other (please specify)

[Answer]: A
