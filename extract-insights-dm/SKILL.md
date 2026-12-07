---
name: extract-insights-dm
description: Use when a podcast episode, interview, or long-form transcript needs an exhaustive, deep extraction of every valuable insight — the user wants a complete nothing-missed readout of an episode, not just the top few takeaways. Triggers: "extract insights from this podcast", "pull every insight from this transcript", "deep insight extraction", "full insights from this episode".
---

# Extract Insights DM

Extract every interesting, novel, surprising, insightful, and otherwise
thought-provoking point from the input — primarily insights related to
the purpose and meaning of life, human flourishing, the role of
technology in the future of humanity, artificial intelligence and its
affect on humans, memes, learning, reading, books, continuous
improvement, and similar topics, but all interesting points count. The
goal is a perfect extraction of ALL the valuable content in the input: no
single valuable point is missed. The output is Markdown with two
sections — SUMMARY, a 25-word summary including who is presenting and the
content being discussed, and INSIGHTS, at least 50 and no more than 100
bullets written as exactly 10-25 words — nothing else.

## Rules

- Do not miss any insights.
- Do not repeat insights.
- Do not start items with the same opening words.
- Do not give warnings or notes; only output the requested sections.
- The types of insights to extract are illustrated by the example
  output below, but all interesting points count — do not limit output
  to what the examples show.

## Steps

1. Extract a summary of the content in 25 words, including who is
   presenting and the content being discussed into a section called
   SUMMARY.
2. Extract the best insights from the input into a section called
   INSIGHTS. These should be the most surprising, insightful, and/or
   interesting insights from the content.

## Output

Only output Markdown, as bulleted lists and not numbered lists — exactly
this shape:

```
SUMMARY

{25-word summary, including who is presenting and the content being discussed}

INSIGHTS:

- {insight, exactly 10-25 words}
- {insight, exactly 10-25 words}
...
```

The pattern's steps ask for both sections, but its example output shows
only INSIGHTS (no SUMMARY); both are kept here. That example output also
contains bullets shorter than 10 words despite the "exactly 10-25 words"
instruction — three verbatim examples of the insight type it extracts:

```
- AI is general purpose thinking technology.
- AI doctors are already better at accuracy AND empathy.
- Courage is stubborness combined with willinginness to take pain
```

Adapted from the Fabric pattern `extract_insights_dm`.
