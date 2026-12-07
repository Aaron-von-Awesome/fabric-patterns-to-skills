---
name: create-aphorisms
description: Use when the user wants existing, known aphorisms about a topic — real sayings, maxims, or quotations from real people with attribution, e.g. collecting 20 aphorisms on a theme. Triggers: "give me aphorisms about X", "famous sayings on this topic", "find quotes about change", "list 20 aphorisms".
---

# Create Aphorisms

Find and print a list of 20 existing, known aphorisms on the topic(s) given in the input, from real people, including the person who said each one at the end. The output is human-readable Markdown: the list of 20 attributed aphorisms — nothing else.

Adapted from the Fabric pattern `create_aphorisms`.

## Rules

- Only existing, known aphorisms from real people — do not invent aphorisms.
- Ensure they don't all start with the keywords given.

## Steps

1. Take the input given and use it as the topic(s) to assemble a list of 20 aphorisms, from real people, and include the person who said each one at the end.

## Output

Human readable Markdown — a list of 20 aphorisms, each ending with the person who said it. No warnings or notes.

```
- {existing, known aphorism} — {person who said it}
...20 items in total
```
