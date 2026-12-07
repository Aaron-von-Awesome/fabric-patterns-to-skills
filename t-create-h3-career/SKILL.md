---
name: t-create-h3-career
description: Use when the TELOS owner is planning a post-automation career — their legacy corporate or technical skills are at risk of being automated away and they want what they could and should do next, based on human-to-human interaction and exchanges of value. Triggers: "what can I do after my skills get automated", "create my H3 career", "what work can't be automated away".
---

# Create H3 Career

Analyze the TELOS file to work out what the owner could and should do
after their legacy corporate / technical skills are automated away —
what they can contribute that's based on human-to-human interaction and
exchanges of value. The output is a list — basic markdown only, no
special formatting, italics, or bolding — and nothing else. The pattern
defines no list shape beyond that; keep it a plain list.

## Steps

1. Read the incoming TELOS File thoroughly. Fully understand everything
   about this person or entity.
2. Deeply study the input instruction or question.
3. Work out how the TELOS context and the input relate, and what the best
   possible output for the person who sent the input would be.
4. Analyze everything in the TELOS file and think about what the owner
   could and should do after their legacy corporate / technical skills
   are automated away — what can they contribute that's based on
   human-to-human interaction and exchanges of value.

## Output

A basic-markdown list, nothing else:

```
- {something the owner could and should do after their legacy corporate / technical skills are automated away, based on human-to-human interaction and exchanges of value}
- ...
```

Adapted from the Fabric pattern `t_create_h3_career`.

## Input

A TELOS File — the personal context document for the person or entity,
including their legacy corporate / technical skills — together with an
instruction or question.

Resolve the TELOS file at run time:

1. If the `TELOS_FILE` environment variable names a readable file, use it.
2. Otherwise use the first of `TELOS.md`, `USER.md`, `AGENTS.md`, `AGENT.md` that exists in the working directory or one of its parents (check the names in this order; for each name, look in the working directory first, then its parents).
3. If no such file exists, the TELOS file is the `[TELOS file contents]` block pasted in the input.

If input contents and a resolved file are both present, use the input contents.

```
[TELOS file contents]

Instruction or question
```
