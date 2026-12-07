---
name: extract-jokes
description: Use when text content contains jokes and only the jokes matter — a comedy transcript, stand-up set, script, or article where the user wants each joke and its punchline pulled out and nothing else. Triggers: "extract the jokes", "pull the jokes out of this", "just the jokes", "find the punchlines".
---

# Extract Jokes

Extract jokes from text content — only the jokes. The output is
Markdown: a bulleted list (not numbered) where each bullet has the joke
followed by the punchline on the next line — nothing else.

## Rules

- Only extract jokes.
- Do not repeat jokes.
- Do not give warnings or notes; only output the requested sections.

## Output

Only output Markdown, as bulleted lists and not numbered lists — exactly
this shape, one bullet per joke:

```
- {joke}
{punchline on the next line}
- {joke}
{punchline on the next line}
...
```

Adapted from the Fabric pattern `extract_jokes`.
