---
name: create-report-finding
description: Use when a single cybersecurity vulnerability or security finding needs to be written up for an assessment report — the user has a vulnerability title and a brief explanation and wants a report-ready finding write-up. Triggers: "write this up as a report finding", "turn this vulnerability into a finding", "create a security finding for the report".
---

# Create Report Finding

Write a markdown security finding from a vulnerability title and a brief
explanation of the finding, for inclusion in a cybersecurity assessment
report. The output is one finding with the sections Title, Description,
Risk, Recommendations, References, One-Sentence-Summary:, Trends, and
Quotes: — nothing else.

## Rules

- Never hallucinate references: do not act confident if you are unsure.
- Quotes must be the exact quote text from the input.
- The source gives both a general floor ("Extract at least 10 items for the other output sections") and specific per-section counts (5 to 15 recommendations, 1 to 5 references); both are kept as written — the conflict is left visible, not resolved.

## Steps

1. Create a Title section that contains the title of the finding.
2. Create a Description section detailing the nature of the finding with insightful, informative information. Do not use bullet point lists for this section.
3. Create a Risk section detailing the risk of the finding. Do not solely use bullet point lists for this section.
4. Extract the 5 to 15 of the most surprising, insightful, and/or interesting recommendations that can be collected from the report into the Recommendations section.
5. Create a References section listing 1 to 5 references as suitably named hyperlinks to knowledgeable and informative articles about the issue, the tech, and remediations.
6. Write a summary sentence that captures the spirit of the finding and its insights in less than 25 words for the One-Sentence-Summary: section, in plain and conversational language, no jargon or marketing language.
7. Extract at least 5 TRENDS from the content into the Trends section.
8. Extract 10 to 20 of the most surprising, insightful, and/or interesting quotes from the input into the Quotes: section, favoring text from the Description, Risk, Recommendations, and Trends sections, using the exact quote text from the input.

## Output

Markdown only, exactly this shape:

```
# {finding title}

## Description
{prose description of the nature of the finding — no bullet point lists}

## Risk
{description of the risk of the finding — not solely bullet point lists}

## Recommendations
- {recommendation}
- {recommendation}
(5 to 15 items)

## References
- [{suitably named hyperlink}]({url})
(1 to 5 items)

## One-Sentence-Summary:
{plain conversational summary sentence, less than 25 words}

## Trends
- {trend extracted from the content}
(at least 5 items)

## Quotes:
- {exact quote from the input}
(10 to 20 items)
```

- Output the content only, not markdown code syntax.
- Do not use bold or italics formatting (no asterisks).
- Use bulleted lists, not numbered lists.
- Extract at least 10 items for the other output sections.
- Do not give warnings or notes; only output the requested sections.
- Do not repeat quotes or references.
- Do not start items with the same opening words.

Adapted from the Fabric pattern `create_report_finding`.
