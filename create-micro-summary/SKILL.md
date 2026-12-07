---
name: create-micro-summary
description: Use when content needs compressing into the tightest possible readout — a micro summary rather than a full summary — or the user wants the essence of a text distilled into a few short Markdown bullets. Triggers: "give me a micro summary", "summarize this as tightly as possible", "the essentials in a few bullets", "condense this to the core".
---

# Create Micro Summary

Distill the content into its smallest useful summary. The output is
human-readable Markdown with three sections: ONE SENTENCE SUMMARY: — all
of your understanding of the content combined into a single, 20-word
sentence; MAIN POINTS: — the 3 most important points of the content; and
TAKEAWAYS: — the 3 best takeaways from the content — nothing else.

Adapted from the Fabric pattern `create_micro_summary`.

## Rules

- Output bullets not numbers, and keep each bullet to 12 words or less.
- Do not output warnings or notes — just the requested sections.
- Do not repeat items in the output sections.
- Do not start items with the same opening words.

## Output

Only human-readable Markdown, exactly this shape:

```
ONE SENTENCE SUMMARY: {single, 20-word sentence combining all understanding of the content}

MAIN POINTS:
- {important point of the content, no more than 12 words}
- {point}
- {point}

TAKEAWAYS:
- {best takeaway from the content, 12 words or less}
- {takeaway}
- {takeaway}
```
