---
name: analyze-threat-report-trends
description: Use when extracting just the trends from a cybersecurity threat report — pulling out the surprising, insightful, or interesting trends without statistics, quotes, or other analysis (e.g. feeding a trend list into a later step). Triggers: "extract the trends from this report", "what are the trends in this threat report", "list the trends in this report", "pull out the key trends".
---

# Analyze Threat Report Trends

Extract the surprising, insightful, and interesting trends from a cybersecurity threat report. The output is Markdown with a single section, TRENDS: — nothing else.

Adapted from the Fabric pattern `analyze_threat_report_trends`.

## Rules

- Do not repeat trends.
- Do not start items with the same opening words.

## Steps

1. Read the entire threat report from an expert perspective, thinking deeply about what's new, interesting, and surprising in the report.
2. Extract up to 50 of the most surprising, insightful, and/or interesting trends from the input in a section called TRENDS:. If there are less than 50 then collect all of them. Make sure you extract at least 20.

## Output

Output Markdown only, without the markdown code syntax — only the content. No bold or italics formatting. Bulleted lists, not numbered lists. Do not give warnings or notes; only output the requested section.

```
TRENDS:
- {a surprising, insightful, and/or interesting trend}
{up to 50, at least 20}
```
