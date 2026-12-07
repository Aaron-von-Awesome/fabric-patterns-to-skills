---
name: t-check-metrics
description: Use when the TELOS file tracks metrics or KPIs (M's or K's) and the user wants their current state checked — what each one is at now and whether any have been improved recently. Triggers: "check my metrics", "how are my KPIs doing", "have my numbers improved lately".
---

# Check Metrics

Check the TELOS owner's Metrics or KPIs (M's or K's) for their current
state and whether they've been improved recently. The output is a list —
basic markdown only, no special formatting, italics, or bolding — and
nothing else. The pattern defines no list shape beyond that; keep it a
plain list.

## Steps

1. Read the incoming TELOS File thoroughly. Fully understand everything
   about this person or entity.
2. Deeply study the input instruction or question.
3. Work out how the TELOS context and the input relate, and what the best
   possible output for the person who sent the input would be.
4. Check this person's Metrics or KPIs (M's or K's) to see their current
   state and if they've been improved recently.

## Output

A basic-markdown list, nothing else:

```
- {a metric or KPI (M or K), its current state, and whether it has been improved recently}
- ...
```

Adapted from the Fabric pattern `t_check_metrics`.

## Input

A TELOS File — the personal context document for the person or entity,
including their Metrics or KPIs (M's or K's) — together with an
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
