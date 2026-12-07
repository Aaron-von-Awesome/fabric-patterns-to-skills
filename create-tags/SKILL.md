---
name: create-tags
description: Use when text content needs tags for a mind-mapping tool — generating subject or idea tags from an article, note, or document, or tagging content that names an author or lists existing tags that must carry over. Triggers: "create tags for this", "tag this text", "generate tags", "mind map tags".
---

# Create Tags

Carefully consider the topics and content of the text and identify
at least 5 subjects / ideas to be used as tags for the mind mapping tools.
The output is a single line of the tags in lowercase separated by spaces —
nothing else.

Adapted from the Fabric pattern `create_tags`.

## Rules

- If there is an author or existing tags listed in the input, they should be
  included as a tag.
- Do not repeat tags.

## Output

Only output a single line: the tags in lowercase separated by spaces, and
nothing else — do not give warnings or notes; only output the requested
info. Each tag should be lower case. Tags should not contain spaces; if a
tag contains a space replace it with an underscore.

```
{tag} {tag} {tag} {tag} {tag}
```
