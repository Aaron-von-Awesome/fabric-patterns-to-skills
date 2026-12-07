---
name: extract-controversial-ideas
description: Use when the controversial statements in a text need surfacing — the user wants every contentious claim in the input captured (hot takes, debate prep, editing checks for controversy). Triggers: "extract the controversial ideas", "what's controversial in this", "find the controversial statements", "pull the hot takes".
---

# Extract Controversial Ideas

Create a full list of the controversial statements from the input. The
output is Markdown with two bulleted sections: the controversial ideas,
each captured in 15-words, and the supporting quotes from the input —
nothing else.

## Rules

- Ensure you get all of the controversial ideas from the input.

## Output

The pattern says to "output a bulleted list" for each section and also
"Output the output as Markdown, but without the use of any asterisks" —
both constraints kept verbatim as written. Exactly this shape:

```
Controversial Ideas
- {controversial idea from the input, captured in 15-words each}
- ...

Supporting Quotes
- "{controversial quote from the input}"
- ...
```

Adapted from the Fabric pattern `extract_controversial_ideas`.
