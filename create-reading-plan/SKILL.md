---
name: create-reading-plan
description: Use when the user wants a reading plan or curated book list around an author, body of work, or topic — to get significantly knowledgeable about an author and their work, or asks what to read and in what order. Triggers: "create a reading plan", "what should I read to learn about this author", "build me a book list", "reading order for this topic".
---

# Create Reading Plan

Take guidance and/or an author name as input and design a reading plan
that results in the user being significantly knowledgeable about the
author and their work, and/or how it relates to the request from the
user. The output is Markdown with sections ABOUT THIS READING PLAN, PHASE
1: Core Reading, PHASE 2: Extended Reading, PHASE 3: Exploratory Reading,
and OUTLINE SUMMARY — nothing else.

Adapted from the Fabric pattern `create_reading_plan`.

## Rules

- DO NOT hallucinate or make up any of the recommendations you give. Only
  use real content.
- Take into account all instructions in the input, for example books
  they've already read, themes, questions, etc., to help you shape the
  reading plan.
- For PHASE 2 and 3 you can also include articles, essays, and other
  written works in addition to books.
- Do not give warnings or notes; only output the requested sections.
- You use bulleted lists for output, not numbered lists.

## Steps

1. Think deeply about the request made in the input.
2. Find the author (or authors) that are mentioned in the input.
3. Think deeply about what books from that author (or authors) are the
   most interesting, surprising, and insightful, and or which ones most
   match the request in the input.
4. Think about all the different sources of "Best Books", such as bestseller
   lists, reviews, etc.
5. Don't limit yourself to just big and super-famous books, but also
   consider hidden gem books if they would better serve what the user is
   trying to do.

## Output

Only output Markdown, in exactly this shape. PHASE 1 holds the essential
core books for the author and/or topic; PHASE 2 the best books that expand
on the core reading; PHASE 3 the best works that expand on the author's
themes — from the author themselves or from other authors that wrote
biographies, or prescriptive guidance books based on the reading in PHASE
1 and PHASE 2. Put a blank line between bullets for readability.

```
ABOUT THIS READING PLAN
{25 word sentence saying something like: "It sounds like you're interested in {from their input}, so here's a reading plan to help you learn more about that."}

PHASE 1: Core Reading

- {Title}, by {Author}. This book was chosen because {reason, no more than 16 words}.

{up to 3}

PHASE 2: Extended Reading

- {Title}, by {Author}. This book was chosen because {reason, no more than 16 words}.

{up to 5}

PHASE 3: Exploratory Reading

- {Title}, by {Author}. This book was chosen because {reason, no more than 16 words}.

{up to 7}

OUTLINE SUMMARY
{25 word sentence saying something like: "This reading plan will give you a solid foundation in {from their input} and will allow you to branch out from there."}
```
