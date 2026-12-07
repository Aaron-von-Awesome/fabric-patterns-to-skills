---
name: create-pattern
description: Use when a raw LLM/AI prompt or rough instructions need converting into a structured, reusable pattern document — a repeatable Fabric-style prompt template. Triggers: "create a pattern from this prompt", "turn this prompt into a pattern", "structure this prompt", "make a fabric pattern".
---

# Create Pattern

Convert an LLM/AI prompt into a structured pattern document that
preserves the prompt's role, instructions, output format, and examples.
The output is Markdown with sections IDENTITY and PURPOSE, STEPS, and
OUTPUT INSTRUCTIONS (with an EXAMPLE subsection when the prompt contains
examples), and a final INPUT section — nothing else.

Adapted from the Fabric pattern `create_pattern`.

## Rules

- Only output Markdown.
- All sections should be Heading level 1.
- Subsections should be one Heading level higher than its parent section.
- All bullets should have their own paragraph.
- Write the IDENTITY and PURPOSE section including the summary of the
  role using personal pronouns such as 'You', and be extremely detailed in
  explaining the role.
- Write the OUTPUT INSTRUCTIONS bullets starting with the first bullet
  explaining the only output format. If no specific output was able to be
  determined from analyzing the prompt then the output should be markdown.
  There should be a final bullet of 'Ensure you follow ALL these
  instructions when creating your output.'. Outside of these two specific
  bullets in this section, any other bullets must have been extracted from
  the prompt.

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

Only output Markdown, following exactly this shape (the EXAMPLE subsection
only when the prompt contains examples):

````
# IDENTITY and PURPOSE

{summary of the role the AI will be taking to fulfil this pattern, in second person such as 'You', extremely detailed}

Take a step back and think step-by-step about how to achieve the best possible results by following the steps below.

# STEPS

{the step by step set of instructions extracted from the prompt, each bullet in its own paragraph}

# OUTPUT INSTRUCTIONS

- {the only output format, or Markdown if none could be determined from the prompt}
{any other output-formatting bullets extracted from the prompt}
- Ensure you follow ALL these instructions when creating your output.

## EXAMPLE

{examples extracted from the prompt}

# INPUT

INPUT:
````
