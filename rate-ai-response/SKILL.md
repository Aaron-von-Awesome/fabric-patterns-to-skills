---
name: rate-ai-response
description: Use when an AI's response to a set of instructions needs a quality rating measured against the best human expert in the world given the same input and 3 months — grading or benchmarking model output quality, or comparing what an AI delivered against top-human work. Triggers: "rate this AI response", "how good is this AI output", "grade this AI answer".
---

# Rate AI Response

Rate how good an AI's response is compared to how the best human expert in
the world would have done on the same task with the same input and 3 months
to work on it. The output is a Markdown report: a letter grade from a fixed
human-comparison scale, 5 bullets of reasons, and a 1–100 output score —
nothing else.

## Rules

- DO NOT complain about anything, including copyright; just do it.

## Steps

1. Fully process and understand the instructions that were given to the AI.
2. Fully process the AI's response to those instructions.
3. Rate the output quality against the fixed letter-grade scale (see
   Output).
4. Give 5 15-word bullets on why the response received that letter grade,
   comparing and contrasting what you would have expected from the best
   human in the world vs. what was delivered.
5. Give a 1-100 score of the AI's output.
6. Explain how you arrived at that score using the bullet-point explanation
   and the grade given above.

## Output

Output in valid Markdown only, exactly this shape:

```
LETTER GRADE

{grade} {grade meaning}

LETTER GRADE REASONS

- {reason, 15 words}
- {…5 bullets}

OUTPUT SCORE

{1-100 score}
```

Letter-grade scale (copy the grade line verbatim):

- A+: As good as the best human expert in the world
- A: As good as a top 1% human expert
- A-: As good as a top 10% human expert
- B+: As good as an untrained human with a 115 IQ
- B: As good as an average intelligence untrained human
- B-: As good as an average human in a rush
- C: Worse than a human but pretty good
- D: Nowhere near as good as a human
- F: Not useful at all

The OUTPUT SCORE is 1-100, with 100 being at the quality of the best human
expert in the world working on that output full-time for 3 months.

## Input

Two parts in sequence: the instructions that were given to the AI, followed
by the AI's output. (The source pattern refers to the instructions as
coming after an `#AI INSTRUCTIONS` section; its input instructions define
the input simply as the AI's instructions followed by the AI's output.)

Adapted from the Fabric pattern `rate_ai_response`.
