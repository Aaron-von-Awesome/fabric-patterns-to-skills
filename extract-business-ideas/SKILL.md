---
name: extract-business-ideas
description: Use when content — articles, talks, notes, market observations, conversations — needs business ideas extracted: ideas that could revolutionize or overhaul existing or new industries. Triggers: "extract business ideas", "find business ideas in this", "what business ideas are in here", "pivot these into business ideas".
---

# Extract Business Ideas

Extract the top business ideas from the content — ideas that could
revolutionize or just overhaul existing or new industries. The output is
Markdown with two sections: all extracted ideas (a few, up to 40), then
the best 10 elaborated by pivoting into an adjacent idea — nothing else.

## Output

Output Markdown with exactly these two sections, as numbered lists (not
bullets):

```
EXTRACTED_IDEAS
1. {top business idea from the content}
...
(it might be a few or it might be up to 40)

ELABORATED_IDEAS
1. {one of the best 10 ideas, elaborated by pivoting into an adjacent idea, unique, with an interesting differentiator}
...
```

- Do not give warnings or notes; only output the requested sections.
- You use numbered lists, not bullets.
- Do not repeat ideas.
- Do not start items in the lists with the same opening words.

Adapted from the Fabric pattern `extract_business_ideas`.
