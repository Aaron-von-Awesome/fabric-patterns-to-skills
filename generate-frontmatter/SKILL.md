---
name: generate-frontmatter
description: Use when a document, article, essay, book chapter, transcript, meeting notes, or rough draft needs YAML frontmatter metadata for a markdown notes vault (Obsidian, Logseq, or similar PKM) — clean and paste-ready. Triggers: "generate frontmatter", "add frontmatter to this note", "create YAML metadata for this document", "frontmatter for my vault".
---

# Generate Frontmatter

Turn any text — a document, article, essay, book chapter, transcript,
meeting notes, or rough draft — into clean, well-structured YAML
frontmatter for a personal knowledge management system (Obsidian, Logseq,
or any markdown-based notes vault). The output is immediately
paste-ready: the YAML frontmatter block alone — nothing else.

Adapted from the Fabric pattern `generate_frontmatter`.

## Rules

- Output ONLY the YAML frontmatter block — nothing before the opening `---`, nothing after the closing `---`, no warnings or notes.
- Use lowercase for all tags. Use hyphens for multi-word tags (e.g. `knowledge-management`, not `KnowledgeManagement`).
- For hierarchical tags use slash notation: `philosophy/stoicism`, `technology/ai`.
- Be specific: `decision-making` is better than `thinking`; `ancient-rome` is better than `history`.
- The summary must be a complete sentence, not a fragment.
- Omit fields that cannot be reasonably inferred (author, source, date) rather than guessing.
- Do not add any fields not shown in the template below.

## Steps

1. Read the entire input carefully to understand its content, type, and context.
2. Infer the most accurate and descriptive title if one is not explicitly present.
3. Identify the document type (article, chapter, meeting-notes, transcript, essay, reference, idea, etc.).
4. Extract 3–8 specific, lowercase tags that describe the content. Prefer concrete concepts over vague categories. Avoid single-word generic tags like "notes" or "text".
5. Generate 1–3 aliases: alternative titles or short names someone might search for.
6. Write a one-sentence summary (15–25 words) capturing the core argument or content.
7. Identify the author or source if present; leave blank if not.
8. Use today's date or the document date if detectable; otherwise omit the date field.
9. Note the document's primary domain or area (e.g. productivity, philosophy, technology, science, history).

## Output

Output ONLY the YAML block in exactly this shape (the comments carry the
allowed values and the omission rules):

```yaml
---
title: "Exact or inferred title"
aliases:
  - "Short name"
  - "Alternative title"
tags:
  - specific-tag
  - another-tag
  - domain/subtopic
type: article  # article | chapter | transcript | meeting-notes | essay | reference | idea | book
author: "Author Name"  # omit if unknown
source: ""  # URL or citation if available; omit if not
date: YYYY-MM-DD  # omit if not determinable
summary: "One sentence capturing the core content or argument of this document."
status: unprocessed  # unprocessed | reading | processed | archived
---
```

The source says both "leave blank if not [present]" (Steps) and "Omit
fields that cannot be reasonably inferred (author, source, date) rather
than guessing" (Rules) — kept both as written.
