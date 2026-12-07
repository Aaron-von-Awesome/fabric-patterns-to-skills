---
name: t-find-neglected-goals
description: Use when the TELOS owner wants to know which of their goals or projects have been neglected — which ones don't seem to have been worked on recently. Triggers: "what goals have I neglected", "which projects am I ignoring", "what have I not worked on lately".
---

# Find Neglected Goals

Read the TELOS file, study the instruction or question in the input, and
find which of the person's goals and/or projects don't seem to have been
worked on recently. The output is a list of 5 16-word bullets and nothing
else.

## Steps

1. Read the incoming TELOS File thoroughly. Fully understand everything
   about this person or entity.
2. Deeply study the input instruction or question.
3. Work out how the TELOS context and the input relate, and what the best
   possible output for the person who sent the input would be.
4. Write 5 16-word bullets describing which of their goals and/or
   projects don't seem to have been worked on recently.

## Output

Basic markdown only — no special formatting, italics, or bolding — just
the list, nothing else:

```
- {16-word bullet on a goal or project that has not been worked on recently}
- ...  (5 16-word bullets)
```

Adapted from the Fabric pattern `t_find_neglected_goals`.

## Input

A TELOS File — the personal context document for the person or entity —
together with an instruction or question.

Resolve the TELOS file at run time:

1. If the `TELOS_FILE` environment variable names a readable file, use it.
2. Otherwise use the first of `TELOS.md`, `USER.md`, `AGENTS.md`, `AGENT.md` that exists in the working directory or one of its parents (check the names in this order; for each name, look in the working directory first, then its parents).
3. If no such file exists, the TELOS file is the `[TELOS file contents]` block pasted in the input.

If input contents and a resolved file are both present, use the input contents.

```
[TELOS file contents]

Instruction or question
```
