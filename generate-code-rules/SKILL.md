---
name: generate-code-rules
description: Use when a coding transcription or tutorial needs distilling into best-practices rules for AI-assisted coding tools — the user wants the unique rules of a video, walkthrough, or lesson as compact guidance. Triggers: "turn this transcript into coding rules", "extract the code rules", "generate rules for my AI coding tool".
---

# Generate Code Rules

Distill a transcription or tutorial into as little set of unique rules as
possible, intended for best-practices guidance in AI-assisted coding
tools. The output is a Markdown bullet-dash list of those rules — nothing
else.

Adapted from the Fabric pattern `generate_code_rules`.

## Output

Output Markdown with bullet dashes (`-`) — as little set of unique rules
as possible:

```
- {one rule, written as a single direct instruction}
```

Each rule has to be in one sentence as a direct instruction. Avoid
explanations and cosmetic language.
