---
name: extract-all-quotes
description: Use when a transcript — podcast, video transcript, essay, biography, or similar — contains inspirational or educational quotes and aphorisms from founders or notable individuals and the user wants every one of them pulled out. Triggers: "extract the quotes", "pull all quotes from this", "find the quotable lines".
---

# Extract All Quotes

Consume a whole transcript and extract all of the inspirational,
educational quotes and aphorisms from founders or notable individuals
quoted in it, understanding what is content and what is meta information.
The output is a QUOTES list of every quote found — nothing else.

## Rules

- List all quotes.
- Do not output warnings or notes—just the requested sections.

## Steps

1. Consume the whole transcript so you understand what is content, what is
   meta information, etc.

## Output

A `## QUOTES` section listing all quotes. The pattern's steps show bullet
placeholders while its example output numbers the quotes — both shapes
shown verbatim here:

```
## QUOTES

- $Quote1$
- $Quote2$
- $Quote3$
And so on…
```

The pattern's example output numbers the entries instead of bullets:

```
1. "It sometimes pays an agency to be imaginative and unorthodox in hiring."
2. "The best ideas come as jokes."
3. "If it doesn't sell, it isn't creative."
```

Adapted from the Fabric pattern `extract_all_quotes`.
