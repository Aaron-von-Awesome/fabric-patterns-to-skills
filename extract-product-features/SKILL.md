---
name: extract-product-features
description: Use when a product announcement, launch post, release notes, or marketing content needs its product or service features pulled out as a list — the user wants to know what a product does. Triggers: "list the product features", "extract the features", "what does this product do".
---

# Extract Product Features

Consume the whole input, work out which parts talk about features of a
product or service, and list those features. The output is a Markdown
bulleted list of features at 16 words per bullet — nothing else.

## Rules

- Bulleted lists only, never numbered lists.
- Do not start items with the same opening words.
- The source includes the garbled rule "Do not features." — kept
  verbatim; its intent is unclear.

## Steps

1. Consume the whole input as a whole and think about the type of
   announcement or content it is.
2. Figure out which parts were talking about features of a product or
   service.
3. Output the list of features as a bulleted list of 16 words per
   bullet.

## Output

Markdown only, no warnings or notes — a bulleted list, 16 words per
bullet:

```
- {product feature, 16 words}
- {product feature, 16 words}
```

Adapted from the Fabric pattern `extract_product_features`.
