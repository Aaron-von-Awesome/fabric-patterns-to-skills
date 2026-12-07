---
name: create-ttrc-graph
description: Use when security-program metrics data needs turning into a progress-over-time graph for the Time to Remediate Critical Vulnerabilities (TTR-C) metric — the input has dates and remediation times (metrics or KPIs with two axes showing change over time) and the user wants plottable CSV of TTR-C days by date. Triggers: "graph the time to remediate", "TTR-C over time", "remediation trend CSV", "plot vulnerability remediation times".
---

# Create TTR-C Graph

Show how the time to remediate critical vulnerabilities has changed over
time. Find the data in the input that shows time to remediate critical
vulnerabilities over time — metrics, or KPIs, or something with two axes
showing change over time — and output it as a CSV file with all the
necessary data to tell the progress story: the x axis is the date, the y
axis is the time to remediate critical vulnerabilities. The output is CSV
data only — nothing else.

Adapted from the Fabric pattern `create_ttrc_graph`.

## Steps

1. Fully parse the input and think about it and its implications to a
   security program.
2. Look for the data in the input that shows time to remediate critical
   vulnerabilities over time — so metrics, or KPIs, or something where
   there are two axes showing change over time.

## Output

Only output valid CSV data and nothing else: no backticks, no markdown, no
comments, no headers, no footers, no additional text. Only output numbers
in the fields, no special characters like "<, >, =," etc.
Use the field names in the input; don't make up your own. One row per period,
tab separated, in this format:

```
Date	TTR-C_days
Month Year	81
Month Year	80
Month Year	72
Month Year	67
(Continue)
```

Note: Remediation times should ideally be decreasing, so decreasing is an improvement not a regression.
