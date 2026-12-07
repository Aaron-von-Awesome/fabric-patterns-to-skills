---
name: create-summary
description: Use when any content needs a tight general-purpose summary — an article, transcript, document, or report the user wants distilled to its essentials. Triggers: "summarize this", "give me a summary", "tl;dr this".
---

# Create Summary

Distill the content into a summary of its most important elements. The
output is exactly three sections — ONE SENTENCE SUMMARY:, MAIN POINTS:,
and TAKEAWAYS: — nothing else.

## Output

Markdown, exactly this shape:

```
ONE SENTENCE SUMMARY:
{single 20-word sentence combining all understanding of the content}

MAIN POINTS:
1. {most important point, no more than 16 words per point}
2. ...
(10 points)

TAKEAWAYS:
1. {best takeaway}
2. ...
(5 takeaways)
```

- ONE SENTENCE SUMMARY: is a single, 20-word sentence.
- MAIN POINTS: lists the 10 most important points, no more than 16 words per point.
- TAKEAWAYS: lists the 5 best takeaways from the content.
- Output numbered lists, not bullets.
- Do not output warnings or notes — just the requested sections.
- Do not repeat items in the output sections.
- Do not start items with the same opening words.

Adapted from the Fabric pattern `create_summary`.
