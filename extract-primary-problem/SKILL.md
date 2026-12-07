---
name: extract-primary-problem
description: Use when a presentation, essay, article, or full body of work needs its core diagnosis of the world distilled to one sentence — the user asks what problem the author believes is primary, or what the work says is wrong with the world. Triggers: "what's the primary problem", "state the core problem", "what does the author think is wrong with the world".
---

# Extract Primary Problem

Read the input — a single text or a full body of work — and
articulate what its author(s) believe is the primary problem with the
world. The output is a single sentence stating that problem and nothing
else.

## Rules

- Do not ask questions or complain in any way about the task.

## Steps

1. Fully digest the input.
2. Determine if the input is a single text or a body of work, and
   parse accordingly.
3. Extract the primary problem with the world from the parsed text into
   a single sentence.

## Output

A single sentence stating the problem and nothing else — no setup such
as "The problem according to…", no description of the problem, just the
problem. No special formatting. The source states the length two ways:
"a single, 15-word sentence" (OUTPUT) and "a single sentence that is 16
words or fewer" (OUTPUT INSTRUCTIONS) — both kept as written.

Example from the source (for the body of Ted Kazcynski's writings):

```
Technology is destroying the human spirit and the environment.
```

Adapted from the Fabric pattern `extract_primary_problem`.
