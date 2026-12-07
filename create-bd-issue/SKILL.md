---
name: create-bd-issue
description: Use when a natural-language description of work — a bug report, feature request, chore, or task — needs to become a ready-to-run `bd create` command for the bd (Beads) issue tracker, or the user asks to file or track work as a bd issue. Triggers: "create a bd issue", "turn this into a bd create command", "file this in beads", "make an issue from this".
---

# Create BD Issue

Turn a natural-language issue description into a single `bd create`
command for the bd (Beads) issue tracker. Parse the request for its core
action, context, urgency, technical domain, time constraints,
dependencies, and acceptance criteria, and encode them in the command's
flags. The output is the command line alone — nothing else.

## Steps

1. Parse the input to understand: what is being requested (the core
   action/fix/feature), any context or background, urgency or priority
   signals, technical domain (for labels), time-related constraints,
   dependencies or blockers, acceptance criteria.
2. Determine the issue type: bug (something is broken), feature (new
   capability), task (work that needs doing; default), epic (large
   multi-part effort), chore (maintenance/cleanup).
3. Assess priority: P0 = production down, security breach, data loss;
   P1 = major functionality broken, blocking release; P2 = standard work
   (default); P3 = nice to have, can wait; P4 = someday/maybe, ideas.
4. Select appropriate labels (limit to 1-4): domain (frontend, backend,
   api, db, infra, mobile), category (ux, perf, security, docs,
   tech-debt), size (quick-win, spike, refactor).
5. Construct the optimal command: title 3-8 words in imperative mood;
   description 1-3 sentences if complex; only include flags that add
   value (skip defaults).

## Output

A single `bd create` command and nothing else — no markdown code blocks,
no explanations, no warnings. Use double quotes for all string values and
escape any internal quotes with backslash. If the description is short,
use -d; if long, suggest --body-file. Prefer explicit type when not
"task". Only include priority when not P2 (default). Only include labels
when they add categorization value. Order flags: type, priority, labels,
then others.

```
bd create "{imperative title, 3-8 words}" -t {type} -p {priority} -l {labels} {other flags as needed}
```

Available flags:

- `--title "string"` or positional first arg: Issue title (imperative mood: "Add...", "Fix...", "Update...")
- `-d, --description "string"`: Issue description (context, acceptance criteria, notes)
- `-t, --type TYPE`: bug|feature|task|epic|chore|merge-request|molecule|gate|agent|role|rig|convoy|event (default: task)
- `-p, --priority P0-P4`: P0=critical, P1=high, P2=normal (default), P3=low, P4=wishlist
- `-l, --labels strings`: Comma-separated labels (e.g., ux,backend,docs)
- `-a, --assignee string`: Who should work on this
- `-e, --estimate int`: Time estimate in minutes
- `--due string`: Due date (+6h, +1d, +2w, tomorrow, next monday, 2025-01-15)
- `--defer string`: Hide until date (same formats as --due)
- `--deps strings`: Dependencies (e.g., 'bd-20' or 'blocks:bd-15')
- `--parent string`: Parent issue ID for hierarchical child
- `--acceptance string`: Acceptance criteria
- `--design string`: Design notes
- `--notes string`: Additional notes
- `--external-ref string`: External reference (e.g., 'gh-9', 'jira-ABC')
- `--ephemeral`: Mark as ephemeral (not exported)
- `--prefix string` or `--rig string`: Create in specific rig
- `--repo string`: Target repository for issue

Type-specific flags:

- Molecules: `--mol-type swarm|patrol|work`
- Agents: `--agent-rig string`, `--role-type polecat|crew|witness|refinery|mayor|deacon`
- Events: `--event-actor string`, `--event-category string`, `--event-payload string`, `--event-target string`
- Gates: `--waits-for string`, `--waits-for-gate all-children|any-children`

Adapted from the Fabric pattern `create_bd_issue`.
