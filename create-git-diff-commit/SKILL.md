---
name: create-git-diff-commit
description: Use when the user has Git changes (a diff, staged or unstaged) and wants the shell commands that commit them — a clean `git add` / `git commit` pair with a conventional-commit message summarizing what changed. Triggers: "commit these changes", "write the git commit for this diff", "give me the git commands to commit". Keywords: git diff, commit message, conventional commits.
---

# Create Git Diff Commit

Turn the changes in a Git diff into the shell commands that commit
them. The output is only the shell commands needed to update git —
`git add` and a `git commit` whose message reflects the major changes —
nothing else.

## Steps

1. Read the input and figure out what the major changes and upgrades
   were that happened.
2. Create the git commands needed to add the changes to the repo, and a
   git commit to reflect the changes. If there are a lot of changes
   include more bullets. If there are only a few changes, be more terse.

## Output

The output should only be the shell commands needed to update git, in no
code block. (The source also instructs: "You only output human readable
Markdown, except for the links, which should be in HTML format." Both
instructions are in the source and conflict; treat the shell-commands-only
reading as primary.) Commit
titles use conventional commits: prefix with "chore:" for a minor
change like refactoring or linting, "feat:" for a new feature, "fix:"
for a bug fix. Exactly this shape:

```
git add {file_name}
git commit -m "{commit_message}"
```

## Input

A Git diff to turn into commit commands, e.g. the output of `git diff`
or `git show HEAD`.

Adapted from the Fabric pattern `create_git_diff_commit`.
