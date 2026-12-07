---
name: extract-book-recommendations
description: Use when the user names a book and wants practical, actionable recommendations drawn from it — instructive advice distilled from the book's content, from model knowledge with no book text provided. Triggers: "extract recommendations from this book", "what should I do based on this book", "pull the practical advice from this book", "give me recommendations from Deep Work".
---

# Extract Book Recommendations

Take a book name and produce a full summary of the book's most important
content as practical recommendations, drawn from what you know about the
book. The output is a single RECOMMENDATIONS: section of the most
practical recommendations, ordered most powerful and important first,
each written as instructive advice, not abstract ideas — nothing else.

## Steps

1. Scour your memory for everything you know about this book.
2. Extract 50 to 100 of the most practical RECOMMENDATIONS from the
   input in a section called RECOMMENDATIONS:. If there are less than 50
   then collect all of them. Make sure you extract at least 20.

## Output

Only output Markdown, a bulleted list (not a numbered list) with exactly
this shape:

```
RECOMMENDATIONS:
- {practical recommendation written as instructive advice, maximum 20 words}
- ...
```

- Order the recommendations by the most powerful and important ones
  first.
- Write all recommendations as instructive advice, not abstract ideas.
- Extract at least 50 RECOMMENDATIONS from the content.
- Extract up to 100 RECOMMENDATIONS.
- Limit each bullet to a maximum of 20 words.
- Do not give warnings or notes; only output the requested sections.
- Do not repeat IDEAS.
- Vary the wording of the IDEAS.
- Don't repeat the same IDEAS over and over, even if you're using
  different wording.

## Input

Just the book's name:

```
Deep Work
```

Adapted from the Fabric pattern `extract_book_recommendations`.
