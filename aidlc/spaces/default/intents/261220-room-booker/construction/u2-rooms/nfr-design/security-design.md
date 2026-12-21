# Security Design: u2-rooms

There is still no sign-in and no roles. The design treats everything typed as untrusted input.

| Requirement | Design |
|---|---|
| NFR2.5 | The Api validates the body before calling Store: the name trimmed and not empty; the capacity a JSON integer from 1 to 2147483647 (true, 8.5, "8", null and a missing field are refused). A refusal is 400 with a `detail` naming the field; a capacity above the bound says "Capacity must be a whole number from 1 to 2147483647." The framework's own rejection of a malformed body goes through the existing one-sentence handler from u1-skeleton, so it is never a list or a 500. |
| NFR2.6 | Store's functions take the name and capacity as bound parameters in each engine's own style (never joined into the SQL text). No SQL text is built by joining a typed value. A test saves a name containing quotes and SQL words and reads it back unchanged. |
| NFR2.7 | The Api reads `X-User` through one small function that percent-decodes it and treats a malformed value as no name; the room routes ignore the name, so a bad header cannot change their answer. |

No encryption, rate limiting or security headers are added: nothing sensitive is stored and none is required.

## Sources

- `security-requirements.md` of this Unit; `rules.md` BR2.1, BR2.2, BR2.6
- the security design of u1-skeleton: the one-sentence handler and the fixed 500 sentence

## Assumptions & Open Questions

None.
