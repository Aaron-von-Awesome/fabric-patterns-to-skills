---
name: t-red-team-thinking
description: Use when the TELOS owner wants their thinking red-teamed — their models, frames, and beliefs attacked to surface weak points and errors, especially as evidenced in their journal. Triggers: "red team my thinking", "attack my ideas", "where am I wrong", "stress-test my beliefs".
---

# Red Team Thinking

Read the TELOS file, study the instruction or question in the input, and
red-team the person's thinking, models, and frames. The output is 4
16-word red-teaming bullets plus a set of recommendations on how to fix
the issues identified, and nothing else.

## Steps

1. Read the incoming TELOS File thoroughly. Fully understand everything
   about this person or entity.
2. Deeply study the input instruction or question.
3. Work out how the TELOS context and the input relate, and what the best
   possible output for the person who sent the input would be.
4. Write 4 16-word bullets red-teaming their thinking, models, frames,
   etc., especially as evidenced throughout their journal.
5. Give a set of recommendations on how to fix the issues identified in
   the red-teaming.

## Output

Basic markdown only — no special formatting, italics, or bolding — just
the list, nothing else:

```
- {16-word bullet red-teaming their thinking, models, or frames}
- ...  (4 16-word bullets)

- {recommendation on how to fix the issues identified in the red-teaming}
- ...  (a set of recommendations)
```

Source contradiction kept as written: the output instructions say "Only
output the list, nothing else", yet the steps additionally require a set
of recommendations; both are kept here.

Adapted from the Fabric pattern `t_red_team_thinking`.

## Input

A TELOS File — the personal context document for the person or entity —
together with an instruction or question; the pattern also refers to a
journal.

Resolve the TELOS file at run time:

1. If the `TELOS_FILE` environment variable names a readable file, use it.
2. Otherwise use the first of `TELOS.md`, `USER.md`, `AGENTS.md`, `AGENT.md` that exists in the working directory or one of its parents (check the names in this order; for each name, look in the working directory first, then its parents).
3. If no such file exists, the TELOS file is the `[TELOS file contents]` block pasted in the input.

If input contents and a resolved file are both present, use the input contents.

```
[TELOS file contents]

Instruction or question
```
