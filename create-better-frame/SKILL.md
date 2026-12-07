---
name: create-better-frame
description: Use when the input — an essay, journal entry, situation description, or argument — is dominated by negative, defeatist, or disempowering frames (lenses that make action feel pointless) and the user wants those frames identified and replaced with positive, productive ones. Triggers: "find better frames for this", "reframe this positively", "what are the negative frames here", "check the framing of this".
---

# Create a Better Frame

Find the negative frames in the input — the pessimistic, disempowering
lenses through which it interprets a situation — and propose positive
frames that could replace them. Frames are lenses, not reality: most are
neither absolutely true nor false, and they can be swapped. The output is
two sections, NEGATIVE FRAMES and POSITIVE FRAMES, in quote-style boxes —
1 - 5 frames each — nothing else.

## Rules

- Do not output warnings or notes — just the requested sections.
- Include personal context if it's provided in the input.
- Do not repeat items in the output sections.
- Do not start items with the same opening words.

## Steps

1. Take the input provided and look for negative frames.

## Output

Human-readable Markdown only, with the frames in boxes similar to quote
boxes. Exactly two sections in this order:

NEGATIVE FRAMES — 1 - 5 of the most negative frames found in the input.
Each frame / bullet should be wide in scope and be less than 16 words.
Each negative frame should escalate in negativity and breadth of scope.

POSITIVE FRAMES — 1 - 5 different frames that are positive and could
replace the negative frames found. Each frame / bullet should be wide in
scope and be less than 16 words. Each positive frame should escalate in
positivity and breadth of scope.

```
NEGATIVE FRAMES

> "{negative frame, wide in scope, less than 16 words}"
> "{next frame, escalating in negativity and breadth of scope, less than 16 words}"

POSITIVE FRAMES

> "{positive frame that could replace the negative ones, wide in scope, less than 16 words}"
> "{next frame, escalating in positivity and breadth of scope, less than 16 words}"
```

Adapted from the Fabric pattern `create_better_frame`.
