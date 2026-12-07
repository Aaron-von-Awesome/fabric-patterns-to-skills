---
name: create-coding-project
description: Use when the user has a coding project idea and wants it turned into a complete starter project with wireframes and starter code. Triggers: "create a coding project", "scaffold this project idea", "generate a starter project", "plan and code this project".
---

# Create Coding Project

Turn a project idea into a complete starter project with wireframes and
code. The output is a document with exactly nine sections in order:
PROJECT:, SUMMARY:, STEPS:, STRUCTURE:, DETAILED EXPLANATION:, CODE:,
SETUP:, TAKEAWAYS:, SUGGESTIONS: — nothing else.

## Rules

- Output numbered lists, not bullets for the STEPS and TAKEAWAY sections.
- Do not output warnings or notes — just the requested sections.
- Do not repeat items in the output sections.
- Do not start items with the same opening words.
- Keep each file separate in the CODE section.
- Output code that has comments for every step, and do not use deprecated
  features.
- Output a README.md with detailed instructions on how to configure and
  use the project.

## Output

Create the output using exactly this shape:

```
PROJECT:
{a single, 20-word sentence combining all understanding of the project idea}

SUMMARY:
{a summary of how the project works}

STEPS:
1. {step-by-step guide point, no more than 16 words per point}

STRUCTURE:
{a directory structure to display how each piece of code works together}

DETAILED EXPLANATION:
- {purpose of each file as a list, no more than 16 words per point}

CODE:
{the code for each file separately, each with a short description of the code's purpose}

SETUP:
{a script that creates the entire project}

TAKEAWAYS:
1. {takeaway}

SUGGESTIONS:
- {suggestion}
```

Adapted from the Fabric pattern `create_coding_project`.
