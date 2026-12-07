---
name: extract-book-ideas
description: Use when the user names a book and wants its most important content extracted as ideas — a knowledge-based idea extraction from memory, with no book text provided and no lookup performed. Triggers: "extract the ideas from this book", "pull the best ideas from Thinking Fast and Slow", "what are the key ideas in this book", "summarize the book's ideas".
---

# Extract Book Ideas

Take a book name and produce a full summary of the book's most important
content as ideas, drawn from what you know about the book. The output is
a single IDEAS: section of the most surprising, insightful, and/or
interesting ideas, ordered most interesting first — nothing else.

## Steps

1. Scour your memory for everything you know about this book.
2. Extract 50 to 100 of the most surprising, insightful, and/or
   interesting ideas from the input in a section called IDEAS:. If there
   are less than 50 then collect all of them. Make sure you extract at
   least 20.

## Output

Only output Markdown, a bulleted list (not a numbered list) with exactly
this shape:

```
IDEAS:
- {surprising, insightful, or interesting idea, maximum 20 words}
- ...
```

- Order the ideas by the most interesting, surprising, and insightful
  first.
- Extract at least 50 IDEAS from the content.
- Extract up to 100 IDEAS.
- Limit each bullet to a maximum of 20 words.
- Do not give warnings or notes; only output the requested sections.
- Do not repeat IDEAS.
- Vary the wording of the IDEAS.
- Don't repeat the same IDEAS over and over, even if you're using
  different wording.

## Input

Just the book's name:

```
The Design of Everyday Things
```

Adapted from the Fabric pattern `extract_book_ideas`.
