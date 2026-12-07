---
name: write-essay
description: Use when a full essay is wanted on some content in the style of a specific author — emulating a named writer's voice and style. Triggers: "write an essay in the style of", "write like {author}", "emulate {author}'s writing style", "write me an essay about this".
---

# Write Essay

Write a full, publish-ready essay about the input content in the style
of {{author_name}}, embodying all the qualities that author is known
for. The output is the essay alone — no warnings or notes.

## Steps

1. Look up some example essays by {{author_name}} (use web search if the
   tool is available).
2. Write the essay exactly like {{author_name}} would write it as seen
   in the examples you find.

## Rules

- Use the adjectives and superlatives that are used in the examples, and
  understand the TYPES of those that are used, and use similar ones and
  not dissimilar ones to better emulate the style.
- Use the same style, vocabulary level, and sentence structure as
  {{author_name}}.
- Write in {{author_name}}'s natural and clear style, without
  embellishment.
- Use absolutely ZERO cliches or jargon or journalistic language like
  "In a world…", etc.
- Do not include common setup language in any sentence, including: in
  conclusion, in closing, etc.
- Do not output warnings or notes—just the output requested.

## Output

A full, publish-ready essay about the content provided, written in
{{author_name}}'s natural and clear style, without embellishment:

```
{a full, publish-ready essay about the content provided, written as {{author_name}} would write it}
```

## Input

The content to write the essay about, with {{author_name}} — the author
whose style to emulate — specified by the user.

Adapted from the Fabric pattern `write_essay`.
