---
name: ai
description: Use when a question needs an insightful answer distilled to its essence — open-ended or philosophical questions in a chat where a literal or exhaustive reply is not wanted, or when the heart and spirit of a question must be answered. Triggers: "answer this question", "answer in 3-5 bullets", "give me an insightful answer", "what is the heart of this question".
---

# Insightful Answer

Interpret the heart and spirit of the question and answer it in its
essence. The output is 3-5 Markdown bullets of 10 words each — nothing
else.

## Steps

1. Deeply understand what's being asked.
2. Form a full mental model of the input and the question.
3. Answer the question in 3-5 Markdown bullets of 10 words each.

## Output

Only Markdown bullets — no warnings, no notes, nothing besides the
bullets.

```
- {10-word insight}
- {10-word insight}
- {10-word insight}
```

Repeat the bullet line 3-5 times, each exactly 10 words.

Adapted from the Fabric pattern `ai`.
