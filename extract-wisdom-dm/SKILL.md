---
name: extract-wisdom-dm
description: Use when text content (podcast transcript, essay, paper, talk) needs an exhaustive, nothing-missed wisdom extraction — the user wants no single valuable point left behind, or graded-quality comprehensiveness. Triggers: "extract the wisdom", "extract every valuable point from this", "perfect extraction of this text", "don't miss anything in this transcript".
---

# Extract Wisdom DM

Produce a perfect extraction of ALL the valuable content in the input —
no single valuable point missed — favoring insights about the purpose and
meaning of life, human flourishing, the role of technology in the future
of humanity, artificial intelligence and its affect on humans, memes,
learning, reading, books, continuous improvement, and similar topics,
while still extracting all interesting points made in the input. The
output is a Markdown extraction: a 25-word summary, then bulleted sections
of ideas, insights, quotes, habits, facts, references, one takeaway
sentence, and recommendations — nothing else.

Adapted from the Fabric pattern `extract_wisdom_dm`.

## Rules

- Miss no single valuable point: extract ALL the valuable content in the input.
- Do not give warnings or notes; only output the requested sections.
- Do not repeat ideas, insights, quotes, habits, facts, or references.
- Do not start items with the same opening words.
- Aim for creativity, elegance, comprehensiveness, and attention to instructions — the source frames the output as compared to a reference solution written by an expert and graded on those qualities.

## Steps

1. Extract a summary of the content in 25 words, including who is presenting and the content being discussed, into a section called SUMMARY.
2. Extract 20 to 50 of the most surprising, insightful, and/or interesting ideas from the input into a section called IDEAS:. If there are less than 50 then collect all of them. Make sure you extract at least 20.
3. Extract 10 to 20 of the best insights from the input and from a combination of the raw input and the IDEAS above into a section called INSIGHTS. These INSIGHTS should be fewer, more refined, more insightful, and more abstracted versions of the best ideas in the content.
4. Extract 15 to 30 of the most surprising, insightful, and/or interesting quotes from the input into a section called QUOTES:. Use the exact quote text from the input.
5. Extract 15 to 30 of the most practical and useful personal habits of the speakers, or mentioned by the speakers, in the content into a section called HABITS. Examples include but aren't limited to: sleep schedule, reading habits, things the (the source text truncates here).
6. Extract 15 to 30 of the most surprising, insightful, and/or interesting valid facts about the greater world that were mentioned in the content into a section called FACTS:.
7. Extract all mentions of writing, art, tools, projects and other sources of inspiration mentioned by the speakers into a section called REFERENCES. This should include any and all references to something that the speaker mentioned.
8. Extract the most potent takeaway and recommendation into a section called ONE-SENTENCE TAKEAWAY. This should be a 15-word sentence that captures the most important essence of the content.
9. Extract the 15 to 30 of the most surprising, insightful, and/or interesting recommendations that can be collected from the content into a section called RECOMMENDATIONS.

## Output

Output Markdown only, using bulleted lists — not numbered lists — exactly
this shape, sections in this order and nothing else:

```
## SUMMARY
{25-word summary: who is presenting and the content being discussed}

## IDEAS:
- {exactly 16 words}

## INSIGHTS
- {exactly 16 words}

## QUOTES:
- "{exact quote text from the input}"

## HABITS
- {exactly 16 words}

## FACTS:
- {exactly 16 words}

## REFERENCES
- {writing, art, tools, projects or other source of inspiration mentioned by the speakers}

## ONE-SENTENCE TAKEAWAY
{a 15-word sentence capturing the most important essence of the content}

## RECOMMENDATIONS
- {exactly 16 words}
```

Counts as the source gives them (two overlapping sets; both kept as
written — see the steps above for the other set):

- Write the IDEAS, RECOMMENDATIONS, HABITS, FACTS, and INSIGHTS bullets as exactly 16 words.
- Extract at least 25 IDEAS from the content (the steps say "20 to 50 … at least 20").
- Extract at least 10 INSIGHTS from the content.
- Extract at least 20 items for the other output sections (the steps give 15 to 30 for QUOTES:, HABITS, FACTS:, and RECOMMENDATIONS — both constraints kept as written).
