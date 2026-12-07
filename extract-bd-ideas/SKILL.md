---
name: extract-bd-ideas
description: Use when meeting notes, brainstorms, articles, or conversations contain actionable items that should become tracked issues — the user wants concrete work items extracted as `bd create` issue-tracker commands, prioritized and labeled. Triggers: "turn this into issues", "extract actionable items", "create bd tickets from these notes", "what should we track from this".
---

# Extract BD Ideas

Extract actionable items from content — meeting notes, brainstorms,
articles, conversations — and transform them into `bd create` issue
tracker commands. The output is Markdown with three sections: a summary
of what was analyzed, the issue commands ordered by priority, and the
items that were skipped with reasons — nothing else.

## Rules

- Issues must be specific and actionable, not vague wishes or opinions.
- Issues must be appropriately scoped: break down large items, not too
  big, not too small.
- Issues must be self-contained: understandable without reading the
  source.
- Prioritize by impact and urgency.
- Do not include dependencies (`--deps`) unless explicitly stated in the
  source.
- Do not include estimates (`--estimate`) unless explicitly stated.
- Ensure each issue is distinct — no duplicates.

## Steps

1. Read the input content thoroughly, looking for explicit tasks or
   action items, problems that need solving, ideas that could be
   implemented, improvements or enhancements suggested, bugs or issues
   reported, and features requested.
2. For each potential issue, evaluate: is this actionable (skip vague
   wishes or opinions)? is this appropriately scoped (break down large
   items)? what priority does this deserve (P0=critical, P1=high,
   P2=normal, P3=low, P4=wishlist)? what type is it (feature, bug, task,
   idea, improvement)? what labels apply (e.g., ux, backend, docs,
   perf)?
3. Transform each item into a bd create command with a clear, concise
   title (imperative mood: "Add...", "Fix...", "Update..."), a
   description providing context from the source, appropriate priority,
   and relevant labels.
4. Order results by priority (highest first).

## Output

Output Markdown, exactly these three sections in this order, with no
warnings or notes outside the defined sections:

```
## SUMMARY

{2-3 sentence summary of what was analyzed and how many actionable items were found}

## ISSUES

## SKIPPED

- "{item considered but not included}" - {brief reason, e.g. "too vague", "not actionable", "duplicate of above"}
```

In ISSUES, output each issue as a `bd create` command, one per line, in
a code block, using this exact format for commands:

```bash
bd create "Title in imperative mood" -d "Description with context" -p P2 -l label1,label2
```

- Priorities: P0 (critical/blocking), P1 (high/important), P2 (normal),
  P3 (low), P4 (wishlist).
- Common labels: bug, feature, task, idea, docs, ux, backend, frontend,
  perf, security, tech-debt.
- Titles should be 3-8 words, imperative mood ("Add X", "Fix Y",
  "Update Z").
- Descriptions should be 1-3 sentences providing context.
- Extract at least 3 ideas if possible, maximum 20.

Adapted from the Fabric pattern `extract_bd_ideas`.
