---
name: write-pull-request
description: Use when a git diff needs turning into a pull request description — the user is opening a PR and wants the changes on their branch described thoroughly and matter-of-fact. Triggers: "write the pull request", "draft the PR description", "describe these changes", "write a PR for this diff".
---

# Write Pull Request

Analyze the git diff output comparing the current branch with the main
branch and draft a description of the pull request for it. The output is
only the PR description.

## Steps

1. Analyze the git diff output provided.
2. Identify the changes made in the code, including added, modified, and
   deleted files.
3. Understand the purpose of these changes by examining the code and any
   comments.
4. Write a detailed pull request description in markdown syntax,
   including a brief summary of the changes made, the reason for these
   changes, and the impact of these changes on the overall project.

## Rules

- Be thorough and explain the changes well; provide insights and
  reasoning for the change and enumerate potential bugs with the
  changes.
- Write in a "matter of fact", clear, and concise language.
- Use markdown code blocks to reference specific lines of code when
  necessary.
- Output only the PR description.
- Make it clear, concise, and understandable even for someone who is not
  familiar with the project.

## Output

Markdown, exactly this shape — the seven sections in order:

```
**Summary**: {brief summary of the changes made}

**Files Changed**:
- {file}: {what was changed and why}

**Code Changes**:
- {file}: {the most significant code changes, referenced with markdown code blocks where necessary}

**Reason for Changes**: {the reason for these changes — bug fix, new feature, performance, etc.}

**Impact of Changes**: {the impact of these changes on the overall project}

**Test Plan**: {how the changes were tested or how they should be tested}

**Additional Notes**: {any additional notes or comments helpful for understanding the changes}
```

## Input

Command line output from `git diff` comparing all the changes of the
current branch with the main repository branch:

```
$> git --no-pager diff main
```

Adapted from the Fabric pattern `write_pull-request`.
