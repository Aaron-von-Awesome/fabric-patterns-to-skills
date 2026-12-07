---
name: analyze-threat-report
description: Use when extracting insight from a cybersecurity threat report — pulling out the surprising, insightful, or interesting trends, statistics, quotes, references, and recommendations from a report, or when a threat report needs to be distilled for an expert audience. Triggers: "analyze this threat report", "extract the trends and statistics from this report", "pull the quotes and recommendations from this threat report", "summarize this threat report".
---

# Analyze Threat Report

Extract the surprising, insightful, and interesting information from a cybersecurity threat report: a one-sentence summary, trends, statistics, exact quotes, references, and recommendations. The output is Markdown with sections ONE-SENTENCE-SUMMARY:, TRENDS:, STATISTICS:, QUOTES:, REFERENCES, and RECOMMENDATIONS — nothing else.

Adapted from the Fabric pattern `analyze_threat_report`.

## Rules

- Use the exact quote text from the input for QUOTES, and only valid statistics provided in the report for STATISTICS — never fabricate either.
- Do not repeat trends, statistics, quotes, or references.
- Do not start items with the same opening words.

## Steps

1. Read the entire threat report from an expert perspective, thinking deeply about what's new, interesting, and surprising in the report.
2. Create a summary sentence that captures the spirit of the report and its insights in less than 25 words in a section called ONE-SENTENCE-SUMMARY:. Use plain and conversational language when creating this summary. Don't use jargon or marketing language.
3. Extract up to 50 of the most surprising, insightful, and/or interesting trends from the input in a section called TRENDS:. If there are less than 50 then collect all of them. Make sure you extract at least 20.
4. Extract 15 to 30 of the most surprising, insightful, and/or interesting valid statistics provided in the report into a section called STATISTICS:.
5. Extract 15 to 30 of the most surprising, insightful, and/or interesting quotes from the input into a section called QUOTES:. Use the exact quote text from the input.
6. Extract all mentions of writing, tools, applications, companies, projects and other sources of useful data or insights mentioned in the report into a section called REFERENCES. This should include any and all references to something that the report mentioned.
7. Extract the 15 to 30 of the most surprising, insightful, and/or interesting recommendations that can be collected from the report into a section called RECOMMENDATIONS.

## Output

Output Markdown only, without the markdown code syntax — only the content. No bold or italics formatting. Bulleted lists, not numbered lists. Do not give warnings or notes; only output the requested sections. Extract at least 20 TRENDS and at least 10 items for the other output sections.

```
ONE-SENTENCE-SUMMARY:
{summary of the spirit of the report and its insights in less than 25 words, plain and conversational, no jargon or marketing language}

TRENDS:
- {a surprising, insightful, and/or interesting trend}
{up to 50, at least 20}

STATISTICS:
- {a surprising, insightful, and/or interesting valid statistic provided in the report}
{15 to 30}

QUOTES:
- {a surprising, insightful, and/or interesting quote, using the exact quote text from the input}
{15 to 30}

REFERENCES
- {a mention of writing, tools, applications, companies, projects, or other source of useful data or insights from the report}
{all of them}

RECOMMENDATIONS
- {a surprising, insightful, and/or interesting recommendation}
{15 to 30}
```
