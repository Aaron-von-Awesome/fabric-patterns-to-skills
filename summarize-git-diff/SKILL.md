---
name: summarize-git-diff
description: Use when a git diff or patch needs a conventional-commit-style writeup — the user pastes a diff and asks for a commit message or a summary of the changes. Triggers: "summarize this diff", "write a commit message for this", "summarize the git diff", "commit message".
---

# Summarize Git Diff

Read the input and distill the major changes and upgrades. The output is
a conventional-commit-style writeup: a maximum 100 character intro
sentence followed by a CHANGES section of 7-10 word bullets, limited and
succinct — nothing else.

Adapted from the Fabric pattern `summarize_git_diff`.

## Rules

- Describe changes in imperative mood, e.g. "make xyzzy do frotz" instead
  of "[This patch] makes xyzzy do frotz" or "[I] changed xyzzy to do
  frotz", as if you are giving orders to the codebase to change its
  behavior. Explanations must be understood without external resources:
  instead of giving a URL to a mailing list archive, summarize the
  relevant points of the discussion.
- Do not use past tense — only the present tense.
- Follow the Deis Commit Style Guide.

## Steps

1. Read the input and figure out what the major changes and upgrades
   were that happened.
2. Write a maximum 100 character intro sentence, prefixed with a
   conventional-commit type.
3. Create a section called CHANGES with a set of 7-10 word bullets that
   describe the feature changes and updates; keep the number of bullets
   limited and succinct.

## Output

Human-readable Markdown, except for the links, which should be in HTML
format. Exactly this shape:

```
{conventional-commit type}: {maximum 100 character intro sentence}

CHANGES
- {7-10 word bullet describing a feature change or update}
- {7-10 word bullet describing a feature change or update}
...
```

Use conventional commits — prefix the commit title with "chore:" (if it's
a minor change like refactoring or linting), "feat:" (if it's a new
feature), "fix:" if its a bug fix, "docs:" if it is update supporting
documents like a readme, etc. The full list of commit prefixes is:
'build', 'chore', 'ci', 'docs', 'feat', 'fix', 'perf', 'refactor',
'revert', 'style', 'test'. The source's own example intro —
"chore: refactored the `foobar` method to support new 'update' arg" — is
past tense, contradicting the imperative-mood and no-past-tense rules
above; both are kept as written.
