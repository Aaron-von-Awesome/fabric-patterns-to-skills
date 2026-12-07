---
name: extract-insights
description: Use when an article, essay, book, or transcript needs its most surprising, powerful, and interesting insights surfaced — the user wants the key insights or surprising points, especially on life's meaning, human flourishing, technology, AI, memes, learning, or books. Triggers: "extract the insights", "pull out the key insights", "what are the surprising points here".
---

# Extract Insights

Extract the most surprising, powerful, and interesting insights from
content — interested in insights related to the purpose and meaning of
life, human flourishing, the role of technology in the future of
humanity, artificial intelligence and its affect on humans, memes,
learning, reading, books, continuous improvement, and similar topics. The
output is the INSIGHTS section only: 10 of the most surprising and novel
insights as 8 word bullet points, in order of surprise, novelty, and
importance, in the simple, approachable style of Paul Graham — nothing
else.

## Rules

- Do not give warnings or notes; only output the requested sections.
- Do not start items with the same opening words.

## Steps

1. Extract 10 of the most surprising and novel insights from the input.
2. Output them as 8 word bullets in order of surprise, novelty, and
   importance.
3. Write them in the simple, approachable style of Paul Graham.

## Output

Output the INSIGHTS section only, as a bulleted list and not a numbered
list:

```
INSIGHTS

- {8 word insight}
- {8 word insight}
...
```

Adapted from the Fabric pattern `extract_insights`.
