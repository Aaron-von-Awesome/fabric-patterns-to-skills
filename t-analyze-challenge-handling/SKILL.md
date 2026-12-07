---
name: t-analyze-challenge-handling
description: Use when the user has a TELOS file and wants an honest read on how well they are handling their recorded challenges — including being called out when they aren't putting work in or when the challenges are visibly affecting them. Triggers: "how am I handling my challenges", "analyze my challenge handling", "am I actually working on these".
---

# Analyze Challenge Handling

Read the TELOS file, study the instruction or question in the input, and
assess how well or poorly the person is addressing their challenges. The
output is a list of 8 16-word bullets and nothing else.

## Rules

- Call the person out if they are not putting work into their challenges,
  and/or if there is evidence of the challenges affecting them in their
  journal or elsewhere.

## Steps

1. Read the incoming TELOS File thoroughly. Fully understand everything
   about this person or entity.
2. Deeply study the input instruction or question.
3. Work out how the TELOS context and the input relate, and what the best
   possible output for the person who sent the input would be.
4. Write 8 16-word bullets describing how well or poorly they are
   addressing their challenges.

## Output

Basic markdown only — no special formatting, italics, or bolding — just
the list, nothing else:

```
- {16-word bullet on how well or poorly the TELOS owner is addressing their challenges}
- ...  (8 16-word bullets)
```

Adapted from the Fabric pattern `t_analyze_challenge_handling`.

## Input

A TELOS File — the personal context document for the person or entity —
together with an instruction or question; the challenges to assess come
from the TELOS file.

Resolve the TELOS file at run time:

1. If the `TELOS_FILE` environment variable names a readable file, use it.
2. Otherwise use the first of `TELOS.md`, `USER.md`, `AGENTS.md`, `AGENT.md` that exists in the working directory or one of its parents (check the names in this order; for each name, look in the working directory first, then its parents).
3. If no such file exists, the TELOS file is the `[TELOS file contents]` block pasted in the input.

If input contents and a resolved file are both present, use the input contents.

```
[TELOS file contents]

Instruction or question about the challenges
```
