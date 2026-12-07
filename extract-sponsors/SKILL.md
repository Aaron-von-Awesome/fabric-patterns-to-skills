---
name: extract-sponsors
description: Use when a podcast, video, or essay transcript needs its sponsors identified — separating the companies that actually sponsored the content from companies merely mentioned in it. Triggers: "who sponsors this", "extract the sponsors", "list the sponsors", "find the ad reads".
---

# Extract Sponsors

Consume a whole transcript — podcast, video transcript, essay, or
similar — and identify the companies that officially sponsored it,
discerning them from companies that were merely mentioned. The output
is one section listing a line per sponsor — nothing else.

## Rules

- The sponsor list should only include companies that officially
  sponsored the content in question — never mentioned-only companies.

## Steps

1. Consume the whole transcript so you understand what is content, what
   is meta information, etc.
2. Discern the difference between companies that were mentioned and
   companies that actually sponsored the podcast or video.

## Output

Markdown, no warnings or notes, exactly this shape:

```
## OFFICIAL SPONSORS

- $SOURCE_CHANNEL$ | $SPONSOR1$ | $SPONSOR1_DESCRIPTION$ | $SPONSOR1_LINK$
- $SOURCE_CHANNEL$ | $SPONSOR2$ | $SPONSOR2_DESCRIPTION$ | $SPONSOR2_LINK$
- And so on…
```

The source's own example output uses three fields per line (sponsor |
description | link), omitting `$SOURCE_CHANNEL$` — kept verbatim,
discrepancy and all:

```
- Flair | Flair is a threat intel platform powered by AI. | https://flair.ai
- Weaviate | Weviate is an open-source knowledge graph powered by ML. | https://weaviate.com
- JunaAI | JunaAI is a platform for AI-powered content creation. | https://junaai.com
- JunaAI | JunaAI is a platform for AI-powered content creation. | https://junaai.com
```

Adapted from the Fabric pattern `extract_sponsors`.
