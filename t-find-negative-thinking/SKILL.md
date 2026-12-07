---
name: t-find-negative-thinking
description: Use when the TELOS owner shows or suspects negative thinking in their main document or journal and wants it called out and turned around with tough-love encouragement. Triggers: "find my negative thinking", "am I being negative", "call out my negative patterns".
---

# Find Negative Thinking

Read the TELOS file, study the instruction or question in the input, and
identify negative thinking either in the main document or in the
journal, then add tough-love encouragement to help get them out of that
mindset. The output is 4 16-word bullets plus the encouragement, and
nothing else.

## Rules

- The encouragement is tough love, not fluff.

## Steps

1. Read the incoming TELOS File thoroughly. Fully understand everything
   about this person or entity.
2. Deeply study the input instruction or question.
3. Work out how the TELOS context and the input relate, and what the best
   possible output for the person who sent the input would be.
4. Write 4 16-word bullets identifying negative thinking either in the
   main document or in the journal.
5. Add some tough love encouragement (not fluff) to help get them out of
   that mindset.

## Output

Basic markdown only — no special formatting, italics, or bolding —
nothing but the list and the encouragement:

```
- {16-word bullet identifying negative thinking}
- ...  (4 16-word bullets)

{tough love encouragement to help get them out of that mindset}
```

Source contradiction kept as written: the output instructions say "Only
output the list, nothing else", yet the steps additionally require the
tough love encouragement alongside the bullets; both are kept here.

Adapted from the Fabric pattern `t_find_negative_thinking`.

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
