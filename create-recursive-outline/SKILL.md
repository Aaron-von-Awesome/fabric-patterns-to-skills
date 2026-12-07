---
name: create-recursive-outline
description: Use when a complex task, project, or idea needs to be broken down into a hierarchical outline — structuring an article, planning an application or development project, or decomposing work into manageable, actionable subtasks. Triggers: "break this down into an outline", "recursively outline this project", "decompose this task".
---

# Create Recursive Outline

Break a complex task, project, or idea into a hierarchical outline,
recursively decomposing each component until every subtask is simple
enough to need no further breakdown. The output is Markdown of nested
bullet points — main components as top-level bullets with subtasks
indented beneath them, with brief explanations where needed — nothing
else.

## Steps

1. Identify the main task or project.
2. Determine the overall purpose or goal of the task.
3. Create a high-level outline of the main components or sections needed to complete the task.
4. For each main component or section:
   - Identify its specific purpose.
   - Break it down into smaller subtasks or subsections.
   - Continue this process recursively until each subtask is simple enough to not require further breakdown.
5. Review the entire outline to ensure completeness and logical flow.
6. Present the finalized recursive outline.

## Output

Markdown only, as hierarchical bullet points, exactly this shape:

```
- **{main component or section}** — {brief explanation or clarification where necessary}
  - {subtask}
    - {sub-subtask}
  - {subtask}
- **{main component or section}**
  - {subtask}
```

- Main components are top-level bullets; subtasks are indented under their parent tasks, recursively.
- Use formatting (bold, italic) to highlight key points or task categories.
- The lowest level tasks must be simple and actionable, requiring no further explanation.
- If the task is an article: include a brief introduction stating the article's purpose, outline main sections with subsections, and break down each section into key points or paragraphs.
- If the task is an application: include a brief description of the application's purpose, outline main components (e.g. frontend, backend, database), break down each component into specific features or development tasks, and include specific implementation information as necessary (e.g. one sub-task might read "Store user-uploaded files in an object store").

Adapted from the Fabric pattern `create_recursive_outline`.
