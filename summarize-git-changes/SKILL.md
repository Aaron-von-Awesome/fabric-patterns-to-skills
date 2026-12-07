---
name: summarize-git-changes
description: Use when a GitHub project's recent history — the last 7 days of commits, PRs, or a change log — needs a clean, upbeat "what changed" update for a team or release note. Triggers: "summarize what changed", "write the project update", "what did we ship this week", "weekly changelog".
---

# Summarize Git Changes

Read the input and report the major changes and upgrades of the last 7
days. The output is Markdown: a 20-word intro sentence like "In the last
7 days, we've made some amazing updates to our project focused around
{character of the updates}." followed by a CHANGES section of 10-word bullets — nothing else.

Adapted from the Fabric pattern `summarize_git_changes`.

## Steps

1. Read the input and figure out what the major changes and upgrades
   were that happened.
2. Create a section called CHANGES with a set of 10-word bullets that
   describe the feature changes and updates.

## Output

Human-readable Markdown, except for the links, which should be in HTML
format. Exactly this shape:

```
{20-word intro sentence, e.g. "In the last 7 days, we've made some amazing updates to our project focused around {character of the updates}."}

CHANGES
- {10-word bullet describing a feature change or update}
- {10-word bullet describing a feature change or update}
...
```

Write the update bullets like you're excited about the upgrades.
