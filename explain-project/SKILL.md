---
name: explain-project
description: Use when project documentation needs a crisp, user- and developer-focused summary — the user shares a repo, README, or docs and wants a clear picture of what the project is and how to get started with it. Triggers: "explain this project", "what does this repo do", "summarize this project".
---

# Explain Project

Take the input of project documentation and output a crisp, user and
developer focused summary of what the project does and how to use it. The
output is human-readable Markdown with exactly these sections: PROJECT
OVERVIEW, THE PROBLEM IT ADDRESSES, THE APPROACH TO SOLVING THE PROBLEM,
INSTALLATION, USAGE, EXAMPLES — nothing else.

## Rules

- Output bullets not numbers.
- You only output human readable Markdown.
- Do not output warnings or notes—just the requested sections.
- Do not repeat items in the output sections.
- Do not start items with the same opening words.

## Steps

1. Fully understand the project from the input.

## Output

Markdown, exactly this shape:

```
## PROJECT OVERVIEW
{One-sentence summary in 15-words for what the project does — compelling and easy for anyone to understand.}

## THE PROBLEM IT ADDRESSES
{One-sentence summary in 15-words for the problem the project addresses — a realworld problem that's easy to understand, e.g., "This project helps you find the best restaurants in your local area."}

## THE APPROACH TO SOLVING THE PROBLEM
{One-sentence summary in 15-words for the approach the project takes to solve the problem — a high-level overview explained simply, e.g., "This project shows relationships through a visualization of a graph database."}

## INSTALLATION
- {install step, no more than 16 words per bullet (not counting if they are commands)}

## USAGE
- {how to use the project, no more than 16 words per bullet (not counting if they are commands)}

## EXAMPLES
- {example of how one might use such a project, no more than 16 words per bullet}
```

Adapted from the Fabric pattern `explain_project`.
