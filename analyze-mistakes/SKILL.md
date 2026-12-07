---
name: analyze-mistakes
description: Use when the input pairs past beliefs or predictions that turned out wrong with current beliefs or predictions to examine — decision reviews, calibration checks, or the user asking why they were wrong, what thinking mistakes they keep making, or where current predictions mirror old bad reasoning. Triggers: "why was I wrong", "analyze my past mistakes", "check my predictions for bad thinking", "spot my flawed reasoning".
---

# Analyze Mistakes

Identify the mistaken thought patterns behind a person's past wrong beliefs and apply them to their current predictions. The output is three sections of 15-word bullets — PAST MISTAKEN THOUGHT PATTERNS, POSSIBLE CURRENT ERRORS, and RECOMMENDATIONS — nothing else.

Adapted from the Fabric pattern `analyze_mistakes`.

## Rules

- Analyze what could be wrong with the current predictions not factually, but thinking-wise, based on previous mistakes.
- Do not give warnings or notes; only output the requested sections.
- Do not start items with the same opening words.

## Steps

1. Fully digest the input: examples of things the person thought previously, combined with the fact that they were wrong, plus some other current beliefs or predictions to apply the analysis to.
2. Identify the nature of the mistaken thought patterns in the previous beliefs or predictions that turned out to be wrong.
3. Add the current predictions and beliefs to the map of those patterns.
4. Flag where the current predictions fit a past mistaken pattern, e.g. "You've made the mistake of _________ before, which is a general trend for you, and your current prediction of ______________ seems to fit that pattern. So maybe adjust your probability on that down by 25%."

## Output

Output Markdown only, exactly this shape:

```
PAST MISTAKEN THOUGHT PATTERNS
- {15-word bullets outlining the main mental mistakes that were being made before}

POSSIBLE CURRENT ERRORS
- {15-word bullets indicating where similar thinking mistakes could be causing or affecting current beliefs or predictions}

RECOMMENDATIONS
- {15-word bullets recommending how to adjust current beliefs and/or predictions to be more accurate and grounded}
```

## Input

Past thoughts that turned out wrong, plus the current beliefs or predictions to check against them:

```
Past predictions I was wrong about:
- I believed {past belief or prediction}, but {the fact that it was wrong}.

Current beliefs and predictions:
- I currently believe/predict {current belief or prediction}.
```
