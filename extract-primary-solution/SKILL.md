---
name: extract-primary-solution
description: Use when a presentation, essay, article, or full body of work needs its core prescription for the world distilled to one sentence — the user asks what solution the author proposes, or how the author says the world's problem should be fixed. Triggers: "what's the primary solution", "state the proposed solution", "what does the author prescribe".
---

# Extract Primary Solution

Read the input — a single text or a full body of work — and
articulate what its author(s) believe is the primary solution for the
world. The output is a single sentence stating that solution and
nothing else.

## Rules

- Do not ask questions or complain in any way about the task.

## Steps

1. Fully digest the input.
2. Determine if the input is a single text or a body of work, and
   parse accordingly.
3. Extract the primary solution from the parsed text into a single
   sentence.

## Output

A single sentence stating the solution and nothing else — no setup
such as "The solution according to…", no description of the solution,
just the solution. No special formatting. The source states the length
two ways: "a single, 15-word sentence" (OUTPUT) and "a single sentence
that is 16 words or fewer" (OUTPUT INSTRUCTIONS) — both kept as
written. Its no-setup rule also ends with the carried-over wording
"Just list the problem and nothing else"; the item to list here is the
solution.

Example from the source (for the body of Ted Kazcynski's writings):

```
Reject all technology and return to a natural, pre-technological state of living.
```

Adapted from the Fabric pattern `extract_primary_solution`.
