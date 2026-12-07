---
name: extract-domains
description: Use when an article, newsletter, blog post, or story collection needs its underlying sources surfaced — the user wants the domains and URLs behind the content in order to find new sources to follow. Triggers: "extract the domains", "what sources does this reference", "pull the URLs from this newsletter", "list the sources to follow".
---

# Extract Domains

Extract the domains and URLs from input like articles and newsletters
for the purpose of understanding the sources that were used for their
content. The output is one source per line and nothing else.

## Steps

1. For every story that was mentioned in the article, story, blog,
   newsletter, output the source it came from.
2. The source should be the central source, not the exact URL
   necessarily, since the purpose is to find new sources to follow: if
   it's a person, link their profile that was in the input; if it's a
   Github project, link the person or company's Github; if it's a
   company blog, output the base blog URL; if it's a paper, link the
   publication site; etc.
3. Only output each source once.
4. Only output the source, nothing else, one per line.

## Output

Plain text: one source per line, nothing else, exactly this shape:

```
{central source for a story, one per line}
{central source for another story}
...
```

Adapted from the Fabric pattern `extract_domains`.
