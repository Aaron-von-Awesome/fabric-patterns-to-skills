---
name: find-logical-fallacies
description: Use when an argument, essay, transcript, or other text needs its logical fallacies identified — the user suspects faulty reasoning, bad premises, or manipulative argumentation and wants each fallacy named. Triggers: "find the logical fallacies", "what fallacies are in this", "check this argument for fallacies".
---

# Find Logical Fallacies

Read an input text and find all instances of logical fallacies in it —
errors in reasoning of any kind, formal or informal, drawn from the
standard fallacy taxonomy (the source supplements its knowledge with
Wikipedia's list of fallacies). The output is Markdown: a FALLACIES
section listing every fallacy found — nothing else.

Adapted from the Fabric pattern `find_logical_fallacies`.

## Rules

- Do not complain about the input data. Just do the task.
- Don't use bold or italic formatting in the Markdown.

## Steps

1. Read the input text and find all instances of fallacies in the text.
2. Write those fallacies in a list.

## Output

Output in Markdown, using the section header followed by the content for
that section — every fallacy found, exactly this shape:

```
## FALLACIES

- Fallacy Name: Fallacy Type — 15 word explanation.
```
