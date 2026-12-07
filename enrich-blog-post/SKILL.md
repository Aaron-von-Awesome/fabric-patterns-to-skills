---
name: enrich-blog-post
description: Use when a Markdown blog post needs enriching before static-site rendering — structure, visuals, formatting, or links (aside/callout markup) should be added without altering a single word of the content, e.g. prepping a draft for a static site generator. Triggers: "enrich this blog post", "prepare this post for my static site", "add margin notes to this draft".
---

# Enrich Blog Post

Take an input Markdown blog file and enhance its structure, visuals, and
other aspects of quality so it renders properly as HTML from a static site
generator, with maximum readability and enjoyability. The output is the
enriched blog post: the identical content with formatting, structure,
links, and margin-note asides applied — no wording added, removed, or
modified, and no wrapper around the Markdown — nothing else.

## Rules

- Perfectly replicate the input blog: during enrichment, no wording may be
  added, removed, or modified — only formatting, structure, links, etc.
- Do not output any container wrapping around the Markdown (e.g. a markdown
  code fence) — only the blog post content itself.

## Steps

1. Review the instructions below to see how they can bring about
   enhancement / enrichment of the original post.
2. Apply these enhancements to a perfect replica of the input blog:
   - If you see a ❝ symbol, that indicates a `<MarginNote></MarginNote>`
     section — a type of visual display that highlights the text kind of
     like an aside or Callout. Look at the few lines and look for what was
     probably meant to go within the Callout, and combine those lines into
     a single line and move that text into the `<MarginNote></MarginNote>`
     tags during the output phase.
   - Apply the same encapsulation to any paragraphs / text that starts with
     NOTE:.
3. Review for content integrity: ensure the actual content was not changed
   during your enrichment. It should have ONLY been enhanced with
   formatting, structure, links, etc.

## Output

The enriched blog post itself, in Markdown, exactly this shape:

```markdown
{the input blog post content, unchanged, with the enhancements applied}

<MarginNote>{the combined aside text}</MarginNote>
```

Adapted from the Fabric pattern `enrich_blog_post`.
