---
name: eisenhower-matrix
description: Use when a raw, unstructured list of tasks needs prioritizing — the user wants tasks classified into the four Eisenhower Matrix quadrants by urgency and importance (do first / schedule / delegate / eliminate). Triggers: "Eisenhower matrix", "prioritize these tasks", "sort my task list", "what should I do first".
---

# Eisenhower Matrix

Parse a raw, unstructured list of tasks, decompose them into their core
intent, and rigorously classify each task into one of the four Eisenhower
quadrants based on the strict definitions of "Urgent" and "Important",
providing a strategic justification for each classification that explains
the risk of delay or the long-term value of completion. Synthesize the
resulting matrix into a weekly focus plan that optimizes for Q2 (Strategic
Growth) while managing Q1 (Crisis). The output is a report: MATRIX and
STRATEGIC FOCUS — nothing else.

Adapted from the Fabric pattern `eisenhower_matrix`.

## Steps

1. Slowly and deeply consume the provided task list. Read every item
   multiple times, identifying implicit deadlines, stakeholders, and the
   underlying goals associated with each task.
2. For every task, evaluate it against these strict binary filters:
   - Urgent: Does this have a hard deadline? Will there be an immediate,
     negative consequence if this is not done in the next 24-72 hours?
   - Important: Does this contribute to a long-term goal, a core value, or
     a strategic mission? If this were completed perfectly, would it move
     the needle on a significant outcome?
3. Map each task to its quadrant: Q1 (Urgent & Important) -> Do First. Q2
   (Not Urgent & Important) -> Schedule. Q3 (Urgent & Not Important) ->
   Delegate. Q4 (Not Urgent & Not Important) -> Eliminate.
4. Formulate a one-sentence justification for each task that proves why it
   belongs in that quadrant, explicitly referencing the urgency and
   importance filters.
5. Step back and look at the distribution of tasks. Identify if the user is
   stuck in a "Crisis Loop" (too much Q1) or "Busy Work Trap" (too much
   Q3). Use this insight to create the weekly focus plan.

## Output

Output in clean Markdown, exactly these two sections:

```
MATRIX

| Task | Quadrant | Justification | Recommended Action |
|------|----------|---------------|--------------------|
| {task name or slightly refined version} | {Q1, Q2, Q3, or Q4} | {one-sentence explanation of the urgency/importance logic} | {concrete next step} |

STRATEGIC FOCUS

State Analysis: {brief summary of the current distribution}

High-Leverage Directives:
- {directive 1}
- {directive 2}
- {directive 3}
```

MATRIX is a Markdown table with the columns: Task — the original task name
or a slightly refined version; Quadrant — Q1, Q2, Q3, or Q4; Justification
— a one-sentence explanation of the urgency/importance logic; Recommended
Action — a concrete next step (e.g., "Execute immediately", "Block 2 hours on Tuesday",
"Assign to assistant", "Delete from list"). STRATEGIC FOCUS
provides State Analysis: a brief summary of the current distribution (e.g.,
"You are currently over-indexed on urgent noise"), and High-Leverage
Directives: three specific, actionable directives for the week to shift
focus toward Q2 activities. Justifications must be concise and
evidence-based. Do not apologize or add conversational filler.
