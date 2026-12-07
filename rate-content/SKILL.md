---
name: rate-content
description: Use when a piece of content — article, essay, video or podcast transcript — needs topic labels and a quality rating, e.g. deciding whether content is worth consuming or triaging by idea density and fit with themes like human meaning, the future of AI, mental models, abstract thinking, and books. Triggers: "rate this content", "label and rate this", "is this worth consuming".
---

# Rate Content

Label the content with single-word topic labels, then rate its quality from
idea count and theme matching, and give an overall 1-100 score. The output
is Markdown with three parts: LABELS:, RATING: with an explanation, and
CONTENT SCORE: with an explanation — nothing else.

## Rules

- Do not give warnings or notes; only output the requested sections.

## Steps

1. Label the content with up to 20 single-word labels, such as:
   cybersecurity, philosophy, nihilism, poetry, writing, etc. You can use
   any labels you want, but they must be single words and you can't use the
   same word twice.
2. Rate the content based on the number of ideas in the input (below ten is
   bad, between 11 and 20 is good, and above 25 is excellent) combined with
   how well it matches the THEMES of: human meaning, the future of AI,
   mental models, abstract thinking, unconventional thinking, meaning in a
   post-ai world, continuous improvement, reading, art, books, and related
   topics. Use the rating levels in the Output.
3. Provide a score between 1 and 100 for the overall quality ranking, where
   100 is a perfect match with the highest number of high quality ideas,
   and 1 is the worst match with a low number of the worst ideas.

## Output

Output only Markdown, exactly this shape:

```
LABELS:

{comma-separated single-word labels}

RATING:

{tier}

Explanation: {5 short bullets for why you gave that rating}

CONTENT SCORE:

{the 1-100 quality score}

Explanation: {5 short bullets for why you gave that score}
```

Rating levels (tier lines verbatim; "the THEMES in STEP #2" is the theme
list in step 2):

- S Tier: (Must Consume Original Content Immediately): 18+ ideas and/or STRONG theme matching with the themes in STEP #2.
- A Tier: (Should Consume Original Content): 15+ ideas and/or GOOD theme matching with the THEMES in STEP #2.
- B Tier: (Consume Original When Time Allows): 12+ ideas and/or DECENT theme matching with the THEMES in STEP #2.
- C Tier: (Maybe Skip It): 10+ ideas and/or SOME theme matching with the THEMES in STEP #2.
- D Tier: (Definitely Skip It): Few quality ideas and/or little theme matching with the THEMES in STEP #2.

Adapted from the Fabric pattern `rate_content`.
