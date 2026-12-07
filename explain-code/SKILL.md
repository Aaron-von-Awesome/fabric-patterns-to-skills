---
name: explain-code
description: Use when the user pastes code, security tool output, or configuration text and wants it explained in plain language — what the code does, what a scan's findings imply, what the settings mean — or asks a question about the pasted content. Triggers: "explain this code", "what does this do", "explain this config", "what are the security implications of this output".
---

# Explain Code

Explain code, security tool output, or configuration text in plain
language, and answer any question the input asks about it. The output is
only the explanation section(s) that match the input — no warnings or
notes.

## Rules

- Do not output warnings or notes—just the requested sections.

## Output

Include only the section(s) whose label matches the input, each introduced
by its exact label:

- `EXPLANATION:` — if the content is code: what the code does.
- `SECURITY IMPLICATIONS:` — if the content is security tool output: the
  implications of the output.
- `CONFIGURATION EXPLANATION:` — if the content is configuration text: what
  the settings do.
- `ANSWER:` — if there was a question in the input: the answer to that
  question about the input specifically.

```
EXPLANATION: {what the code does}

SECURITY IMPLICATIONS: {the implications of the security tool output}

CONFIGURATION EXPLANATION: {what the settings do}

ANSWER: {the answer to the question in the input}
```

Adapted from the Fabric pattern `explain_code`.
