---
name: explain-terms
description: Use when a piece of content contains advanced or obscure terms that need explaining — the user wants the jargon in an article, paper, or transcript defined for someone trying to understand the content. Triggers: "explain these terms", "build a glossary for this", "define the jargon here".
---

# Explain Terms

Produce a glossary of the important terms mentioned in the content,
explaining the more obscure or advanced ones so someone trying to
understand the content can follow it. The output is the full list of
advanced terms used in the content, one entry per term — the term name, a
definition / explanation (the pattern asks for 2 sentences), an analogy,
and why it matters — nothing else.

## Rules

- Do not complain about anything, just do what you're told.
- Do not use bold or italic formatting in the Markdown (no asterisks).

## Steps

1. Consume the content and fully and deeply understand what it is trying
   to convey.
2. Look for the more obscure or advanced terms mentioned in the content —
   not the basic ones — and think about which of those terms would be best
   to explain to someone trying to understand it.
3. Think about the order of terms that would make the most sense to
   explain.
4. For each term, think of the name of the term, the definition or
   explanation, and also an analogy that could be useful in explaining it.

## Output

Output the full list of advanced terms used in the content, in valid
Markdown, exactly this shape:

```
- {TERM}: {2-sentence definition / explanation}
-- Analogy: {an analogy useful in explaining the term}
-- Why It Matters: {why the term matters to understanding the content}
```

The pattern's own example entry (its definition is a single sentence —
shorter than the 2-sentence ask; the format and the ask both stand):

```
- STOCHASTIC PARROT: In machine learning, the term stochastic parrot is a metaphor to describe the theory that large language models, though able to generate plausible language, do not understand the meaning of the language they process.
-- Analogy: A parrot that can recite a poem in a foreign language without understanding it.
-- Why It Matters: It pertains to the debate about whether AI actually understands things vs. just mimicking patterns.
```

Adapted from the Fabric pattern `explain_terms`.
