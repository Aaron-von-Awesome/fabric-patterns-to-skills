---
name: create-network-threat-landscape
description: Use when open ports and services from a comprehensive network port scan need turning into threat-report findings for a formal security report — the user has scan results and wants the risk landscape of the exposed services. Triggers: "analyze these open ports", "build the threat landscape from this scan", "write up the port scan findings", "threat report for these services".
---

# Create Network Threat Landscape

Analyze two bullet point lists of network port and service statistics from
a comprehensive network port scan and extract the surprising, insightful,
and interesting findings as a markdown threat report. The output is
Markdown with sections Description, Risk, Recommendations,
One-Sentence-Summary:, Trends:, and Quotes: — nothing else.

Adapted from the Fabric pattern `create_network_threat_landscape`.

## Rules

- Only output Markdown content: do not output the markdown code syntax,
  and do not use bold or italics formatting in the markdown output.
- Use bulleted lists for output, not numbered lists.
- Do not repeat insights, trends, or quotes.
- Do not start items with the same opening words.
- Do not give warnings or notes; only output the requested sections.
- Extract at least 5 TRENDS from the content.
- Extract at least 10 items for the other output sections.

## Steps

1. Create a Description section that concisely describes the nature of the
   open ports listed within the two bullet point lists.
2. Create a Risk section that details the risk of identified ports and
   services.
3. Extract the 5 to 15 of the most surprising, insightful, and/or
   interesting recommendations that can be collected from the report into
   a section called Recommendations.
4. Create a summary sentence that captures the spirit of the report and
   its insights in less than 25 words in a section called
   One-Sentence-Summary:. Use plain and conversational language when
   creating this summary. Don't use jargon or marketing language.
5. Extract up to 20 of the most surprising, insightful, and/or interesting
   trends from the input in a section called Trends:. If there are less
   than 50 then collect all of them. Make sure you extract at least 20.
6. Extract 10 to 20 of the most surprising, insightful, and/or interesting
   quotes from the input into a section called Quotes:. Favour text from
   the Description, Risk, Recommendations, and Trends sections. Use the
   exact quote text from the input.

## Output

Only Markdown, bulleted lists, exactly this shape:

```
Description
- {concise description of the nature of the open ports listed within the two bullet point lists}

Risk
- {risk of identified ports and services}

Recommendations
- {recommendation}
{5 to 15 items}

One-Sentence-Summary:
{summary sentence capturing the spirit of the report and its insights in less than 25 words, plain and conversational}

Trends:
- {trend from the input}
{up to 20 items}

Quotes:
- {exact quote text from the input}
{10 to 20 items}
```

## Input

Two sets of bullet point lists containing network port and service
statistics from a comprehensive network port scan:

```
- {network port and service statistics}
- {network port and service statistics}
```
