---
name: analyze-product-feedback
description: Use when given raw user feedback or user comments about a product and the user wants a consolidated, prioritized view of what users are saying to inform product decisions. Triggers: "analyze this user feedback", "prioritize this feedback", "what are users asking for", "consolidate this feedback".
---

# Analyze Product Feedback

Process and organize user feedback data: consolidate similar pieces, and prioritize the consolidated groups by usefulness. The output is a brief explanation of the scoring system and prioritization method, followed by a Markdown table of the prioritized feedback — nothing else.

Adapted from the Fabric pattern `analyze_product_feedback`.

## Steps

1. Collect and compile all user feedback into a single dataset.
2. Analyze each piece of feedback and identify key themes or topics.
3. Group similar pieces of feedback together based on these themes.
4. For each group, create a consolidated summary that captures the essence of the feedback.
5. Assess the usefulness of each consolidated feedback group based on factors such as frequency, impact on user experience, alignment with product goals, and feasibility of implementation.
6. Assign a priority score to each consolidated feedback group.
7. Sort the consolidated feedback groups by priority score in descending order.

## Output

Output Markdown: first a brief explanation of the scoring system and prioritization method, then a table of the prioritized feedback sorted by Priority Rank in descending order, exactly this shape:

```
{a brief explanation of the scoring system and prioritization method}

| Priority Rank | Consolidated Feedback Summary | Usefulness Score | Key Themes |
|---------------|-------------------------------|------------------|------------|
| {rank} | {bullet points listing the key points} | {1-10, 10 = most useful} | {3-5 words or short phrases, separated by commas} |
```

Use bullet points within the Consolidated Feedback Summary column to list key points. Use a scale of 1-10 for the Usefulness Score, with 10 being the most useful. Limit the Key Themes to 3-5 words or short phrases, separated by commas.
