---
name: t-extract-intro-sentences
description: Use when the TELOS owner needs a self-introduction — who they are, what they do, and what they're working on — for an intro, bio, or speaker profile, projected concisely and confidently yet humbly. Triggers: "write my intro sentences", "introduce me", "who I am and what I do".
---

# Extract Intro Sentences

Read the TELOS file, study the instruction or question in the input, and
write intro sentences describing who this person is, what they do, and
what they're working on. The output is a list of 5 16-word bullets and
nothing else.

## Rules

- Project who they are concisely and confidently while staying humble
  and grounded.

## Steps

1. Read the incoming TELOS File thoroughly. Fully understand everything
   about this person or entity.
2. Deeply study the input instruction or question.
3. Work out how the TELOS context and the input relate, and what the best
   possible output for the person who sent the input would be.
4. Write 5 16-word bullets describing who they are, what they do, and
   what they're working on.

## Output

Basic markdown only — no special formatting, italics, or bolding — just
the list, nothing else:

```
- {16-word bullet: who they are, what they do, or what they're working on}
- ...  (5 16-word bullets)
```

Adapted from the Fabric pattern `t_extract_intro_sentences`.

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
