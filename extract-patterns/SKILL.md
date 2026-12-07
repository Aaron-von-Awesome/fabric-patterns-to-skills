---
name: extract-patterns
description: Use when a collection of ideas, data points, or observations needs pattern-mining — the user wants recurring ideas and surprising cross-cutting patterns found across multiple sources, notes, or transcripts. Triggers: "find the patterns in this", "what patterns do you see", "extract patterns from these notes", "spot the recurring ideas".
---

# Extract Patterns

Look through a collection of ideas or data or observations for the most
interesting and surprising patterns — where the same idea or observation
kept coming up over and over again. The output is Markdown with five
sections — PATTERNS, META, ANALYSIS, BEST 5, and ADVICE FOR BUILDERS —
nothing else.

## Rules

- Write in the style of someone giving helpful analysis finding patterns.
- Do not give warnings or notes; only output the requested sections.
- Do not repeat patterns.
- Do not start items with the same opening words.

## Steps

1. Think deeply about all the input and the core concepts contained
   within.
2. Extract 20 to 50 of the most surprising, insightful, and/or
   interesting pattern observed from the input into a section called
   PATTERNS.
3. Weight the patterns by how often they were mentioned or showed up in
   the data, combined with how surprising, insightful, and/or interesting
   they are. But most importantly how often they showed up in the data.
4. Capture each pattern as a bullet point of no more than 16 words.
5. In a new section called META, talk through the process of how you
   assembled each pattern, where you got the pattern from, how many
   components of the input lead to each pattern, and other interesting
   data about the patterns. Give the names or sources of the different
   people or sources that combined to form a pattern. For example: "The
   same idea was mentioned by both John and Jane."
6. Capture each META point as a bullet point of no more than 16 words.
7. Add a section called ANALYSIS that gives a one sentence, 30-word
   summary of all the patterns and your analysis thereof.
8. Add a section called BEST 5 that gives the best 5 patterns in a list of
   30-word bullets. Each bullet should describe the pattern itself and why
   it made the top 5 list, using evidence from the input as its
   justification.
9. Add a section called ADVICE FOR BUILDERS that gives a set of 15-word
   bullets of advice for people in a startup space related to the input.
   For example if a builder was creating a company in this space, what
   should they do based on the PATTERNS and ANALYSIS above?

## Output

Only output Markdown, as bulleted lists and not numbered lists. Extract
at least 20 PATTERNS from the content, and limit each idea bullet to a
maximum of 16 words — exactly this shape:

```
PATTERNS

- {pattern observed from the input, a bullet point of no more than 16 words}
- ... {20 to 50}

META

- {how this pattern was assembled, where it came from, how many components of the input lead to it, a bullet point of no more than 16 words}
- ...

ANALYSIS

{one sentence, 30-word summary of all the patterns and your analysis thereof}

BEST 5

- {a best pattern and why it made the top 5 list, using evidence from the input as its justification, a 30-word bullet}
- ... {5}

ADVICE FOR BUILDERS

- {advice for people in a startup space related to the input, based on the PATTERNS and ANALYSIS above, a 15-word bullet}
- ...
```

Adapted from the Fabric pattern `extract_patterns`.
