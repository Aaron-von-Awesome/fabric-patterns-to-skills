---
name: extract-affiliate-products
description: Use when a content transcript (podcast, video, review, essay) needs mining for affiliate opportunities — every product, tool, service, book, course, plant, ingredient, or brand a creator could earn revenue from, whether explicitly promoted, casually mentioned, or demonstrated in use. Triggers: "find affiliate products in this", "what could I promote from this episode", "extract the products mentioned".
---

# Extract Affiliate Products

Extract commercial products, tools, services, and affiliate opportunities
from a content transcript — every entity a creator could earn affiliate
revenue from, whether explicitly promoted, casually mentioned, or
demonstrated in use, since the most valuable are often the products used
without thinking to mention. The output is Markdown with exactly these
sections: SPONSORED CONTENT, ORGANIC AFFILIATE OPPORTUNITIES,
HIGH-CONFIDENCE BUYS, AFFILIATE GAPS — nothing else.

## Rules

- Only output Markdown; do not output warnings, notes, or caveats — only
  the requested sections.
- If a section has no entries, write "None identified."
- Keep entity names exact — do not paraphrase brand names.
- Do not duplicate entries across sections.
- Commission tier is an estimate based on typical affiliate rates for the
  category — label it clearly as estimated.
- Organic mentions are more valuable than sponsored ones for affiliate
  strategy — reflect this in your ordering.

## Steps

1. Read the entire transcript to understand the topic, creator style, and
   audience.
2. Identify every named product, tool, service, book, course, plant,
   ingredient, or brand mentioned or implied.
3. For each entity, determine:
   - The exact name as mentioned (or inferred if clearly implied)
   - The category (tool / product / service / book / course / plant /
     ingredient / brand)
   - Whether it was explicitly recommended, casually mentioned, or
     visually demonstrated
   - The estimated affiliate commission tier (low = <5% / mid = 5-15% / high = >15%)
   - A search-ready query string for finding its affiliate program
4. Separate entities that were explicitly sponsored (paid promotions) from
   organic mentions — organic mentions are often the highest-converting
   affiliate opportunities.
5. Extract a short sentence for each entity explaining why an audience
   member would want to buy it based on how the creator presented it.

## Output

Markdown, exactly these sections in this order:

```
## SPONSORED CONTENT

{Entity} | {Category} | {Search query} | {Commission tier}

## ORGANIC AFFILIATE OPPORTUNITIES

{Entity} | {Category} | {Context (why it was mentioned)} | {Commission tier} | {Search query}

## HIGH-CONFIDENCE BUYS

{Entity} | {One sentence on why the audience would buy it}

## AFFILIATE GAPS

{Need described} | {Suggested category to fill it}
```

- SPONSORED CONTENT: entities the creator was paid to promote.
- ORGANIC AFFILIATE OPPORTUNITIES: products and tools mentioned without a
  paid arrangement — highest conversion potential.
- HIGH-CONFIDENCE BUYS: the 3-5 entities most likely to convert to a purchase, based on how enthusiastically or repeatedly the creator mentioned them.
- AFFILIATE GAPS: categories or needs the creator addressed where no
  specific product was named — these are placement opportunities.

Adapted from the Fabric pattern `extract_affiliate_products`.
