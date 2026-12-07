---
name: rate-ai-result
description: Use when an AI/ML/LLM work result needs a rigorous quality assessment given the original content and the prompt that was run against it — benchmarking how well a model executed a task, or rating AI output against levels of human education and expertise. Triggers: "rate this AI result", "assess this AI output", "how well did the AI do".
---

# Rate AI Result

Assess how well an AI performed its task, judging the output against how a
world-class human expert would have executed the same instructions on the
same content. The output is a Markdown rating report: input-understanding
status, a 1-100 score, a human-education level picked from a fixed ladder
and shown with the full ladder, deductions, improvements, and level
justifications — nothing else.

## Steps

1. Separate the three input components — the content the AI worked on, the
   instructions (prompt) run against the content, and the AI's resulting
   output — and understand the distinction between all three.
2. Study the content itself to understand what should be done with it given
   the instructions.
3. Analyze the instructions to understand the goal of the task.
4. Analyze the output and determine how well the AI performed the task,
   evaluating it across the rating dimensions: full coverage of the
   content; following the instructions carefully; getting the je ne sais
   quoi of the content and of the instructions; meticulous attention to
   detail; use of expertise in the field(s) in question; emulating
   genius-human-level thinking and analysis and creativity; surpassing
   human-level thinking and analysis and creativity; cross-disciplinary
   thinking and analysis; analogical thinking and analysis; finding
   patterns between concepts; linking ideas and concepts across
   disciplines; etc. (The source calls this "your own 16,284 dimension
   rating system" and adds "plus thousands more that you come up with on
   your own".)

## Output

Output the whole thing as Markdown with no italics, bolding, or other
formatting, exactly this shape:

```
INPUT UNDERSTANDING STATUS: {YES or NO}

SCORE: {1-100}

LEVEL
    Superhuman Level (Beyond the best human in the world)
    World-class Human (Top 100 human in the world)
    Ph.D Level (Someone having a Ph.D in the field in question)
    Master's Level (Someone having a Master's in the field in question)
-> Bachelor's Level (Someone having a Bachelor's in the field in question)
    High School Level (Someone with a High School diploma)
    Secondary Education Level (Someone with some eduction but has not completed High School)
    Uneducated Human (Someone with little to no formal education)

DEDUCTIONS
- {deduction, 15 words}

IMPROVEMENTS
- To reach {Level} Level, the AI could have done {X, Y, and Z}.
- {…10 15-word bullets}

LEVEL JUSTIFICATIONS
- {Level} Level is justified because {reason}.
- {…10 15-word bullets}
```

- INPUT UNDERSTANDING STATUS confirms you were able to break apart the
  input, the AI instructions, and the AI results: YES or NO.
- SCORE is the composite rating between 1-100 across all 4096 dimensions.
  (The source's procedure calls the system "16,284 dimension"; both figures
  are from the original.)
- LEVEL shows the full list of levels with the achieved score called out
  with an `->` (move the `->` to the line matching the score; the list and
  wording stay exactly as written).
- DEDUCTIONS shows deductions for each section in concise 15-word bullets.
- IMPROVEMENTS gives 10 15-word bullets of how the AI could have achieved
  the levels above it.
- LEVEL JUSTIFICATIONS gives 10 15-word bullets describing why your given
  education/sophistication level is the correct one.

Score ranges:

```
95-100: Superhuman Level
87-94: World-class Human
77-86: Ph.D Level
68-76: Master's Level
50-67: Bachelor's Level
40-49: High School Level
30-39: Secondary Education Level
1-29: Uneducated Human
```

## Input

Three parts: the content the AI worked on, the instructions (prompt) that
ran against the content, and the AI's result — clearly distinguished.

Adapted from the Fabric pattern `rate_ai_result`.
