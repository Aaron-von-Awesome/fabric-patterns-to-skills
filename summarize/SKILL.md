---
name: summarize
description: Use when any content — an article, transcript, document, essay, or notes — needs a compact structured summary: the single-sentence gist, the main points, or takeaways. Triggers: "summarize this", "give me the main points", "summarize this article", "what are the takeaways".
---

# Summarize

Summarize the input content. The output is a human-readable Markdown
summary in three sections: ONE SENTENCE SUMMARY: (a single 20-word
sentence), MAIN POINTS: (the 10 most important points, no more than 16 words per point), and TAKEAWAYS: (the 5 best takeaways) — nothing else.

Adapted from the Fabric pattern `summarize`.

## Output

Markdown only, numbered lists (not bullets), exactly this shape:

```
ONE SENTENCE SUMMARY:
{a single, 20-word sentence combining all of your understanding of the content}

MAIN POINTS:
1. {important point, no more than 16 words}
2. {important point, no more than 16 words}
...
{the 10 most important points of the content}

TAKEAWAYS:
1. {takeaway}
2. {takeaway}
...
{the 5 best takeaways from the content}
```

Do not output warnings or notes — just the requested sections. Do not
repeat items in the output sections. Do not start items with the same
opening words.

Note - the contract's tension, kept visible: the shape demands exactly 10
points in MAIN POINTS: while the rules forbid repeated items. When the
content has fewer than 10 distinct facts, produce only what the content
supports (no padding, no fabrication, no splitting) and say so in one
line after the section.
