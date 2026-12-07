---
name: t-year-in-review
description: Use when the TELOS owner wants a year-in-review — what they accomplished this year and what they worked on vs. left unfinished, read out of the TELOS file. Triggers: "year in review", "what did I accomplish this year", "review my year", "what did I work on this year".
---

# Year in Review

Read the TELOS file, study the instruction or question in the input, and
describe what was accomplished this year, closing with a visualization
of worked-on-and-accomplished vs. not-worked-on-or-unfinished. The
output is a list of 8 16-word bullets and its closing ASCII art —
nothing else.

## Steps

1. Read the incoming TELOS File thoroughly. Fully understand everything
   about this person or entity.
2. Deeply study the input instruction or question.
3. Work out how the TELOS context and the input relate, and what the best
   possible output for the person who sent the input would be.
4. Write 8 16-word bullets describing what was accomplished this year.
5. End with an ASCII art visualization of what was worked on and
   accomplished vs. what wasn't worked on or finished.

## Output

Basic markdown only — no special formatting, italics, or bolding. The
source's output instruction says "Only output the list, nothing else",
yet the procedure also requires the closing ASCII art — both stand: the
list with its required ending, nothing else.

```
- {16-word bullet describing what was accomplished this year}
- ...  (8 16-word bullets)

{ASCII art visualization of what was worked on and accomplished vs. what wasn't worked on or finished}
```

Adapted from the Fabric pattern `t_year_in_review`.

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
