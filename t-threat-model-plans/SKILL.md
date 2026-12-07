---
name: t-threat-model-plans
description: Use when the TELOS owner wants their life plan threat modeled — what could go wrong with the plan, where it is exposed. Triggers: "threat model my life plan", "what could go wrong with my plan", "how could my life plan fail", "threats to my plan".
---

# Threat Model Plans

Read the TELOS file, study the instruction or question in the input, and
threat model the person's life plan and what could go wrong with it,
then give recommendations. The output is a list of 8 16-word bullets
plus recommendations — nothing else.

## Steps

1. Read the incoming TELOS File thoroughly. Fully understand everything
   about this person or entity.
2. Deeply study the input instruction or question.
3. Work out how the TELOS context and the input relate, and what the best
   possible output for the person who sent the input would be.
4. Write 8 16-word bullets threat modeling the life plan and what could
   go wrong.
5. Provide recommendations on how to address the threats and improve the
   life plan.

## Output

Basic markdown only — no special formatting, italics, or bolding. The
source's output instruction says "Only output the list, nothing else",
yet the procedure also requires recommendations — both stand: the list
and the recommendations, nothing else.

```
- {16-word bullet threat modeling the life plan and what could go wrong}
- ...  (8 16-word bullets)

{recommendations on how to address the threats and improve the life plan}
```

Adapted from the Fabric pattern `t_threat_model_plans`.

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
