---
name: extract-ideas
description: Use when any input needs its important ideas pulled out as a complete list — the user wants every idea from an article, essay, book, or transcript captured as short bullets. Triggers: "extract the ideas", "pull out all the ideas", "list the ideas in this", "what ideas are in this text".
---

# Extract Ideas

Extract all of the ideas from the content. The output is Markdown with a
single section called IDEAS: the FULL list of ideas from the content in
15-word bullet points — nothing else.

## Rules

- Do not omit any ideas.
- Do not repeat ideas.
- Do not start items with the same opening words.
- Do not give warnings or notes; only output the requested sections.

## Steps

1. Fully digest the input provided.
2. Create a map of all the different ideas and facts and references made
   in the input and all the connections between them, for every single
   thing mentioned in the input. E.g., Idea1 --> Is the Parent of -->
   Idea2. Concept3 --> Came from --> Socrates. Etc.
3. Using that map, extract all of the ideas from the content in 15-word
   bullet points.

## Output

Only output Markdown. A section called IDEAS containing the FULL list of
ideas from the content, in 15-word bullet points:

```
IDEAS

- {idea from the content, 15 words}
- {idea from the content, 15 words}
...
```

The template calls for 15-word bullet points; the pattern's own example
bullets run 13 words instead. The 15-word instruction stands as written.

Adapted from the Fabric pattern `extract_ideas`.
