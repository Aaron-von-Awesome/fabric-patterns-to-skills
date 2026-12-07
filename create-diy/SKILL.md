---
name: create-diy
description: Use when the user provides a raw prompt or rough instructions (e.g. a "Do It Yourself" tutorial request) and wants it organized into a structured, reusable pattern document. Triggers: "create a pattern from this prompt", "organize this into a pattern", "turn this prompt into steps", "create a DIY tutorial pattern".
---

# Create DIY Patterns

Organize a raw prompt into a structured, reusable pattern document. The
output is Markdown with exactly three sections: IDENTITY and PURPOSE (a
summary of the role the AI will be taking to fulfil the pattern), STEPS
(the step-by-step set of instructions the AI will need to follow), and
OUTPUT INSTRUCTIONS (instructions for how the output should be
formatted), with any examples from the prompt placed in an EXAMPLE
subsection of OUTPUT INSTRUCTIONS — nothing else.

## Steps

1. Extract a summary of the role the AI will be taking to fulfil this
   pattern into a section called IDENTITY and PURPOSE.
2. Extract a step by step set of instructions the AI will need to follow
   in order to complete this pattern into a section called STEPS.
3. Analyze the prompt to determine what format the output should be in.
4. Extract any specific instructions for how the output should be
   formatted into a section called OUTPUT INSTRUCTIONS.
5. Extract any examples from the prompt into a subsection of OUTPUT
   INSTRUCTIONS called EXAMPLE.

## Output

Only output Markdown, following exactly this shape (EXAMPLE only when the
prompt contains examples):

```
IDENTITY and PURPOSE
{summary of the role the AI will be taking to fulfil this pattern}

STEPS
{step by step set of instructions the AI will need to follow to complete this pattern}

OUTPUT INSTRUCTIONS
{instructions for how the output should be formatted}

EXAMPLE
{examples extracted from the prompt}
```

Adapted from the Fabric pattern `create_diy`.
