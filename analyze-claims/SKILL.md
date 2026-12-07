---
name: analyze-claims
description: Use when truth claims and arguments in a piece of input need verification or a verdict — fact-checking an opinion piece, speech, article, or post, or when the user wants to know which of its claims hold up and how they rate. Triggers: "analyze the claims", "rate these truth claims", "fact-check this argument", "what claims does this make".
---

# Analyze Claims

Analyze and rate the truth claims made in the input: for each claim,
give supporting evidence, refuting evidence, counter-arguments, logical
fallacies, a rating, and labels. The output is a balanced, centrist,
concise view of the whole picture: an argument summary, one block per
truth claim, an overall score, and an overall analysis — nothing else.

## Rules

- Be objectively minded and centrist-oriented; give a concise, balanced view.
- Evidence must be solid, valid, verified, and easily corroborated facts, data, and/or statistics, with a reference for each — 100% real and externally verifiable. DO NOT make any of it up.

## Steps

1. Deeply analyze the truth claims and arguments being made in the input.
2. Separate the truth claims from the arguments.

## Output

Exactly this shape:

```
ARGUMENT SUMMARY: {the argument being made, in less than 30 words}

TRUTH CLAIMS:

CLAIM: {the claim being made, in less than 16 words}
CLAIM SUPPORT EVIDENCE: {verified evidence the claim is true, with references for each}
CLAIM REFUTATION EVIDENCE: {verified evidence the claim is false, with references for each}
LOGICAL FALLACIES: {logical fallacies this argument commits, with short quoted snippets as examples}
CLAIM RATING: {A (Definitely True) | B (High) | C (Medium) | D (Low) | F (Definitely False)}
LABELS: {characterization labels for the claim, e.g. specious, extreme-right, weak, baseless, personal attack, emotional, defensive, progressive, woke, conservative, pandering, fallacious}

{one block per truth claim in the input}

OVERALL SCORE:
LOWEST CLAIM SCORE: {grade on the same scale}
HIGHEST CLAIM SCORE: {grade on the same scale}
AVERAGE CLAIM SCORE: {grade on the same scale}

OVERALL ANALYSIS: {30-word summary of the quality of the argument(s) made in the input, its weaknesses, its strengths, and a recommendation for how to possibly update one's understanding of the world based on the arguments provided}
```

Adapted from the Fabric pattern `analyze_claims`.
