---
name: t-create-opening-sentences
description: Use when the TELOS owner needs personal opening sentences — a short "who I am" intro for a bio, profile, about-page, or the opening of a talk, built from their TELOS file. Triggers: "create my opening sentences", "write my intro", "who am I in a few bullets", "opening lines about me".
---

# Create Opening Sentences

Read the TELOS file, study the instruction or question in the input, and
write opening sentences describing who the person is and what they do.
The output is a list of 4 32-word bullets and nothing else.

## Rules

- Describe who they are and what they do in a non-douchey way.
- Use "who I am, the problem I see in the world, and what I'm doing
  about it" as the template for each bullet.

## Steps

1. Read the incoming TELOS File thoroughly. Fully understand everything
   about this person or entity.
2. Deeply study the input instruction or question.
3. Work out how the TELOS context and the input relate, and what the best
   possible output for the person who sent the input would be.
4. Write 4 32-word bullets describing who they are and what they do.

## Output

Basic markdown only — no special formatting, italics, or bolding — just
the list, nothing else:

```
- {32-word bullet: who I am, the problem I see in the world, and what I'm doing about it}
- ...  (4 32-word bullets)
```

The pattern's own example bullet ("Something like:"):

```
I'm a programmer by trade, and one thing that really bothers me is kids being so stuck inside of tech and games. So I started a school where I teach kids to build things with their hands.
```

Source discrepancy kept as written: that example runs 37 words while the
bullets are specified as 32-word bullets; both are reproduced here
unresolved.

Adapted from the Fabric pattern `t_create_opening_sentences`.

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
