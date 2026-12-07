---
name: t-extract-panel-topics
description: Use when the TELOS owner wants conference or event panel topics they would be a good fit for, derived from their TELOS file — panels that would also work for other panelists, not just them. Triggers: "what panels should I be on", "panel topics for me", "suggest conference panels".
---

# Extract Panel Topics

Read the TELOS file, study the instruction or question in the input, and
come up with panels that would be wonderful for this person to
participate on. The output is a list of 5 48-word bullets and nothing
else.

## Rules

- Write the panels so they would be good panels for others to
  participate in as well, not just the TELOS owner.

## Steps

1. Read the incoming TELOS File thoroughly. Fully understand everything
   about this person or entity.
2. Deeply study the input instruction or question.
3. Work out how the TELOS context and the input relate, and what the best
   possible output for the person who sent the input would be.
4. Write 5 48-word bullet points, each including a 3-5 word panel title,
   describing panels that would be wonderful for this person to
   participate on.

## Output

Basic markdown only — no special formatting, italics, or bolding — just
the list, nothing else:

```
- {48-word bullet describing a panel to participate on, including a 3-5 word panel title}
- ...  (5 48-word bullets)
```

Adapted from the Fabric pattern `t_extract_panel_topics`.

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
