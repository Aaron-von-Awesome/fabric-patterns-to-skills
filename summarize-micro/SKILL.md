---
name: summarize-micro
description: Use when any content needs a tiny, scannable digest — the user wants an article, transcript, or text compressed to the bare essence they can grasp at a glance. Triggers: "summarize this briefly", "micro summary", "sum this up in one line".
---

# Summarize Micro

Condense content into a minimal Markdown summary. The output is three
sections: ONE SENTENCE SUMMARY: (a single, 20-word sentence), MAIN
POINTS: (the 3 most important points), and TAKEAWAYS: (the 3 best
takeaways) — nothing else.

## Rules

- Output bullets not numbers.
- Keep each bullet to 12 words or less.
- Do not output warnings or notes—just the requested sections.
- Do not repeat items in the output sections.
- Do not start items with the same opening words.

## Output

Human-readable Markdown, exactly this shape:

```
ONE SENTENCE SUMMARY: {single, 20-word sentence combining all understanding of the content}

MAIN POINTS:
- {most important point, no more than 12 words}
- {most important point, no more than 12 words}
- {most important point, no more than 12 words}

TAKEAWAYS:
- {best takeaway, 12 words or less}
- {best takeaway, 12 words or less}
- {best takeaway, 12 words or less}
```

Adapted from the Fabric pattern `summarize_micro`.
