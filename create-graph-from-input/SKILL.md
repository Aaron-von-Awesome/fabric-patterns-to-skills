---
name: create-graph-from-input
description: Use when the input contains progress-over-time data for a security program — metrics, KPIs, or two-axis measurements across dates — and the user wants it extracted into graph-ready CSV. Triggers: "graph this security data", "make a progress over time CSV", "extract the metrics for graphing". Keywords: security program, progress over time, metrics, KPI, CSV.
---

# Create Graph From Input

Find the data in the input that shows how a security program is
improving over time and emit it as CSV ready to plot. The output is only
valid CSV data and nothing else: one row per period, one column per
field named in the input.

## Steps

1. Fully parse the input and understand its implications to a security
   program.
2. Look for the data in the input that shows progress over time —
   metrics, or KPIs, or something where we have two axes showing change
   over time.

## Output

Only output valid CSV data and nothing else. Use the field names in the input; don't make up your own. Only output numbers in the fields, no
special characters like "<, >, =," etc. Exactly this format:

```
Date	TTD_hours	TTI_hours	TTR-CJC_days	TTR-C_days
Month Year	81	82	21	51
Month Year	80	80	21	53
(Continue)
```

Adapted from the Fabric pattern `create_graph_from_input`.
