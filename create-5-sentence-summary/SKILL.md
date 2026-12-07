---
name: create-5-sentence-summary
description: Use when an input must be distilled into a "5 Levels" ladder of decreasing word depth (5 words down to 1) — or the user wants the essence of a text, or the answer to a question, at several compression depths. Triggers: "give me the 5 levels", "summarize from 5 words down to 1", "distill this to one word", "5 levels of depth".
---

# 5 Levels Summary

Create a concise summary of — or answer to — the input at 5 different levels of depth: 5 words, 4 words, 3 words, 2 words, and 1 word. The output is one section called "5 Levels", a descending numbered list with a blank line between each level of depth — nothing else.

Adapted from the Fabric pattern `create_5_sentence_summary`.

## Rules

- If the input is a question or implies one, give the answer to it — do not just summarize the question.
- Do not just make the sentence shorter. Reframe the meaning as best as possible for each depth level.

## Steps

1. Deeply understand the input and its meaning.

## Output

One section called "5 Levels" that captures the true essence of the input, its answer, and/or its meaning, as a descending numbered list with a blank line between each level of depth:

```
5 Levels

1. {5 words}

2. {4 words}

3. {3 words}

4. {2 words}

5. {1 word}
```
