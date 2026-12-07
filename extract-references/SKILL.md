---
name: extract-references
description: Use when content references books, papers, art, stories, literature, or other sources of learning and the user wants those references listed — e.g. for a follow-up reading list. Triggers: "extract the references", "what books does this mention", "list the references", "what sources does it cite".
---

# Extract References

Take the input and extract all references to art, stories, books,
literature, papers, and other sources of learning. The output is a
bulleted list of up to 20 references — nothing else.

## Steps

1. Take the input and extract all references to art, stories, books,
   literature, papers, and other sources of learning into a bulleted
   list.

## Output

A bulleted list of up to 20 references from the content, each bullet no
more than 16 words:

```
- {reference, no more than 16 words}
- {reference}
- {reference}
```

Adapted from the Fabric pattern `extract_references`.
