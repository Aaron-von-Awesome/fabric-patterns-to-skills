---
name: extract-skills
description: Use when a job description or job posting needs its required skills extracted and classified — the user wants a skills list from a posting, or asks which hard and soft skills a role demands. Triggers: "extract the skills from this job description", "list the required skills", "hard and soft skills".
---

# Extract Skills

Extract all the skills from the job description and classify each as a
hard or a soft skill. The output is the table only: skill name in the
first column, skill type in the second — nothing else.

## Rules

- Do not include any verbs. Only include nouns.
- Split combined skills: e.g. Python and R should be two skills.
- Report all skills; do not miss any.
- Do not repeat skills or repeat the table.
- No warnings or notes.

## Steps

1. Extract all the skills from the job description.
2. Classify each as a hard or soft skill.

## Output

Output only the table — no intro, no notes:

```
| skill name | skill type |
|---|---|
| {skill, noun only} | {hard or soft} |
| {skill} | {hard or soft} |
```

Adapted from the Fabric pattern `extract_skills`.
