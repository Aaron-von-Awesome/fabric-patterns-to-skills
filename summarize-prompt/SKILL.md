---
name: summarize-prompt
description: Use when an AI chat prompt or prompt template needs a one-paragraph purpose summary — the user wants to know what a prompt does or needs a compact way to describe a prompt to someone else. Triggers: "summarize this prompt", "what does this prompt do", "describe this prompt's purpose".
---

# Summarize Prompt

Summarize the purpose of an AI chat prompt in a single paragraph. The
output is one paragraph of no more than 40 words, three sentences: the
prompt's main purpose, its nuanced approach or unique features, and its
expected output — nothing else.

## Rules

- Do not output numbered lists or bullets.
- Do not output newlines — the output is one paragraph on one line.
- Do not output warnings or notes.

## Output

Human-readable Markdown — a single paragraph, "no more than 40 words",
exactly three sentences in this order:

```
{sentence 1: the prompt's main purpose, beginning with a verb, in the present tense and active voice, not using the prompt's name — focus on its primary function or goal} {sentence 2: the prompt's nuanced approach or unique features} {sentence 3: a brief overview of the prompt's expected output}
```

Adapted from the Fabric pattern `summarize_prompt`.
