---
name: improve-report-finding
description: Use when an existing cybersecurity finding pulled from a penetration test report needs rewriting into an improved, report-ready markdown finding — a rough vulnerability write-up or pentest finding to polish for a security assessment report. Triggers: "improve this report finding", "improve this finding", "polish this pentest finding", "rewrite this security finding".
---

# Improve Report Finding

Improve a security finding that has been pulled from a penetration test
report, writing an improved report finding in markdown. The output is one
finding with the sections Title, Description, Risk, Recommendations,
References, One-Sentence-Summary:, Trends, and Quotes: — nothing else.

## Rules

- Write as a diligent, concise but informative and professional security consultant.
- Never hallucinate references: do not act confident if you are unsure.
- Quotes must be the exact quote text from the input.
- The source gives both a general floor ("Extract at least 10 items for the other output sections") and specific per-section counts (5 to 15 recommendations, 1 to 5 references, 10 to 20 quotes); both are kept as written — the conflict is left visible, not resolved.
- The source's steps create no Trends section of their own, yet the output instructions require "at least 5 TRENDS" and the Quotes step refers to "Trends sections"; the Trends requirement is kept as written (rendered as a step and a section).

## Steps

1. Create a Title section that contains the title of the finding.
2. Create a Description section that details the nature of the finding, including insightful and informative information. Do not solely use bullet point lists for this section.
3. Create a Risk section that details the risk of the finding. Do not solely use bullet point lists for this section.
4. Extract the 5 to 15 of the most surprising, insightful, and/or interesting recommendations that can be collected from the report into a section called Recommendations.
5. Create a References section that lists 1 to 5 references that are suitably named hyperlinks that provide instant access to knowledgeable and informative articles that talk about the issue, the tech and remediations. (source: "suitibly" — normalized)
6. Create a summary sentence that captures the spirit of the finding and its insights in less than 25 words in a section called One-Sentence-Summary:. Use plain and conversational language when creating this summary. Don't use jargon or marketing language.
7. Extract at least 5 TRENDS from the content into the Trends section.
8. Extract 10 to 20 of the most surprising, insightful, and/or interesting quotes from the input into a section called Quotes:. Favour text from the Description, Risk, Recommendations, and Trends sections.

## Output

Markdown only, exactly this shape:

```
# {finding title}

## Description
{prose description of the nature of the finding — not solely bullet point lists}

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

Adapted from the Fabric pattern `improve_report_finding`.
