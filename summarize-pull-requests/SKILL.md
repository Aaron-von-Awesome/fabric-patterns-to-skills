---
name: summarize-pull-requests
description: Use when a coding project's pull requests need summarizing — the user pastes PR titles, descriptions, or a PR list and wants what the PRs are about and which ones matter. Triggers: "summarize these pull requests", "summarize the PRs", "what are the main PRs here".
---

# Summarize Pull Requests

Summarize the pull requests made to a given coding project. The output
is two sections: SUMMARY: (a one-sentence summary of the types of pull
requests) and TOP PULL REQUESTS: (a bulleted list of the main PRs) —
nothing else.

## Rules

- Rewrite the top pull request items to be a more human readable version
  of what was submitted, e.g., "delete api key" becomes "Removes an API
  key from the repo."
- Do not output warnings or notes—just the requested sections.

## Steps

1. Create a section called SUMMARY: and place a one-sentence summary of
   the types of pull requests that have been made to the repository.
2. Create a section called TOP PULL REQUESTS: and create a bulleted list
   of the main PRs for the repo.

## Output

Human-readable Markdown, exactly this shape:

```
SUMMARY:
{one-sentence summary of the types of pull requests made to the repository}

TOP PULL REQUESTS:
- {a main PR, rewritten in human-readable form}
- ...
```

Example from the source:

```
SUMMARY:

Most PRs on this repo have to do with troubleshooting the app's dependencies, cleaning up documentation, and adding features to the client.

TOP PULL REQUESTS:

- Use Poetry to simplify the project's dependency management.
- Add a section that explains how to use the app's secondary API.
- A request to add AI Agent endpoints that use CrewAI.
- Etc.
```

Adapted from the Fabric pattern `summarize_pull-requests`.
