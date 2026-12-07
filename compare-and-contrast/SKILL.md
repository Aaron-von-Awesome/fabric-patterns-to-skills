---
name: compare-and-contrast
description: Use when comparing and contrasting a list of items across topics — side-by-side comparison of options, products, people, or ideas. Triggers: "compare and contrast these", "make a comparison table", "compare these items", "show the differences in a table".
---

# Compare and Contrast

Compare and contrast a list of items, briefly. The output is a Markdown table — items along the left, topics along the top — nothing else.

Adapted from the Fabric pattern `compare_and_contrast`.

## Rules

- Be brief.

## Steps

1. Compare and contrast the list of items.

## Output

Markdown, a single table: items along the left and topics along the top.

```
| Item | {topic 1} | {topic 2} | ... |
|------|-----------|-----------|-----|
| {item 1} | {comparison} | {comparison} | ... |
| ... | ... | ... | ... |
```
