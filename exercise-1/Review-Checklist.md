# Check the answer

Structure: valid JSON; exactly summary, breaking_changes, other_changes and unknowns.
Change entries contain symbol, change, migration (string or null), evidence (array).
Check the supplied schema for all required fields and types.

Meaning: Are changes supported by the diff? Does migration advice follow from it?
Do evidence quotes really support the claim? Does the answer invent an endpoint,
feature or a passed test run? Were unknowns labeled? Is a documentation edit being
mistaken for a behavior change? Do not confuse valid fields with correct facts.

Record: case, prompt version, client/model if known, outcome and evidence.
A successful baseline is valid evidence. No response is required to fail.
