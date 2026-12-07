---
name: t-visualize-mission-goals-projects
description: Use when the TELOS owner wants their missions, goals, and projects visualized — how the missions, goals, and projects relate to one another. Triggers: "visualize my mission goals and projects", "diagram my missions goals and projects", "how do my projects relate to my mission".
---

# Visualize Mission Goals Projects

Read the TELOS file, study the instruction or question in the input, and
create an ASCII art diagram of the relationship between the person's
missions, goals, and projects. The output is the diagram — nothing else.

## Steps

1. Read the incoming TELOS File thoroughly. Fully understand everything
   about this person or entity.
2. Deeply study the input instruction or question.
3. Work out how the TELOS context and the input relate, and what the best
   possible output for the person who sent the input would be.
4. Create an ASCII art diagram of the relationship between the missions,
   goals, and projects (source reads "the relationship my missions,
   goals, and projects" — repaired here).

## Output

Basic markdown only — no special formatting, italics, or bolding. The
source's output instruction says "Only output the list, nothing else"
even though the output is an ASCII art diagram — both stand: the diagram
is the output, and nothing else accompanies it.

```
{ASCII art diagram of the relationship between the missions, goals, and projects}
```

Adapted from the Fabric pattern `t_visualize_mission_goals_projects`.

## Input

A TELOS File — the personal context document for the person or entity,
including their missions, goals, and projects — together with an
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
