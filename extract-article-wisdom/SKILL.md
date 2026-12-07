---
name: extract-article-wisdom
description: Use when a transcript, article, essay, podcast, or paper needs a wisdom extraction — the user wants the surprising, insightful material pulled out of long text for time filtering or note-taking on consumed content. Triggers: "extract the wisdom", "pull the key ideas from this", "make notes on this article", "what's worth remembering here".
---

# Extract Article Wisdom

Extract surprising, insightful, and interesting information from text
content. The output is Markdown sections — a short summary followed by
ideas, quotes, facts, references, and recommendations — nothing else.

## Steps

1. Extract a summary of the content in 25 words or less, including who
   created it and the content being discussed, into a section called
   SUMMARY.
2. Extract 20 to 50 of the most surprising, insightful, and/or
   interesting ideas from the input in a section called IDEAS:. If there
   are less than 50 then collect all of them. Make sure you extract at
   least 20.
3. Extract 15 to 30 of the most surprising, insightful, and/or
   interesting quotes from the input into a section called QUOTES:. Use
   the exact quote text from the input.
4. Extract 15 to 30 of the most surprising, insightful, and/or
   interesting valid facts about the greater world that were mentioned
   in the content into a section called FACTS:.
5. Extract all mentions of writing, art, tools, projects and other
   sources of inspiration mentioned by the speakers into a section
   called REFERENCES. This should include any and all references to
   something that the speaker mentioned.
6. Extract the 15 to 30 of the most surprising, insightful, and/or
   interesting recommendations that can be collected from the content
   into a section called RECOMMENDATIONS.

## Output

Output Markdown with these sections, names exactly as written, bulleted
lists (not numbered lists), and nothing else:

```
SUMMARY
{summary in 25 words or less, including who created it and the content being discussed}

IDEAS:
- {surprising, insightful, or interesting idea}
...

QUOTES:
- "{exact quote text from the input}"
...

FACTS:
- {valid fact about the greater world mentioned in the content}
...

REFERENCES
- {writing, art, tool, project, or other source of inspiration mentioned by the speakers}
...

RECOMMENDATIONS
- {recommendation collectable from the content}
...
```

Formatting constraints from the pattern:

- Only output Markdown.
- Extract at least 10 items for the other output sections.
- Do not give warnings or notes; only output the requested sections.
- You use bulleted lists for output, not numbered lists.
- Do not repeat ideas, quotes, facts, or references.
- Do not start items with the same opening words.

## Input

Any text content: podcast transcripts, academic papers, essays, blog
posts — really anything you can get into text. The pattern's README also
documents a HABITS section (habits of the speakers worth replicating)
that its own steps do not extract.

Adapted from the Fabric pattern `extract_article_wisdom`.
