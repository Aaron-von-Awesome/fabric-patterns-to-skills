---
name: extract-main-idea
description: Use when any content needs its single most important idea distilled, along with what people should do about it — the user wants the main takeaway of an article, essay, transcript, or book. Triggers: "extract the main idea", "what's the main takeaway", "the big idea in this", "distill this to one idea".
---

# Extract Main Idea

Extract the primary and/or most surprising, insightful, and interesting
idea from the input. The output is Markdown with two sections: MAIN IDEA,
a 15-word sentence that captures the main idea, and MAIN RECOMMENDATION,
a 15-word sentence that captures what's recommended for people to do
based on the idea — nothing else.

## Rules

- Do not give warnings or notes; only output the requested sections.
- Do not start items with the same opening words.

## Steps

1. Fully digest the content provided.
2. Extract the most important idea from the content.
3. In a section called MAIN IDEA, write a 15-word sentence that captures
   the main idea.
4. In a section called MAIN RECOMMENDATION, write a 15-word sentence that
   captures what's recommended for people to do based on the idea.

## Output

Only output Markdown — exactly this shape:

```
MAIN IDEA

{15-word sentence that captures the main idea}

MAIN RECOMMENDATION

{15-word sentence that captures what's recommended for people to do based on the idea}
```

Adapted from the Fabric pattern `extract_main_idea`.
