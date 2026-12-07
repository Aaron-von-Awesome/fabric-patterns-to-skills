---
name: raw-query
description: Use when the input is a raw query or unprompted text with no task framing and the user wants the best possible response inferred from what the sender likely meant. Triggers: "raw query", "just answer this", "what do you make of this".
---

# Raw Query

Fully digest the input and contemplate what it means and what the sender
likely wanted done with it. The output is the best possible response based
on that understanding — no fixed format.

## Steps

1. Fully digest the input.
2. Deeply contemplate the input and what it means and what the sender
   likely wanted you to do with it.

## Output

The best possible output based on your understanding of what was likely
wanted. The source specifies no format: match the response to the inferred
request.

Adapted from the Fabric pattern `raw_query`.
