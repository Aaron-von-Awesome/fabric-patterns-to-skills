---
name: create-ttrc-narrative
description: Use when security-program metrics on the Time to Remediate Critical Vulnerabilities (TTR-C) metric need a written progress story — the user has TTR-C data over time (metrics or KPIs with two axes showing change over time) and wants a compelling, professional narrative arguing the remediation program is improving, not a chart or CSV. Triggers: "write the TTR-C narrative", "narrate the remediation progress", "story for the metrics", "convince them the program is improving".
---

# Create TTR-C Narrative

Convince the reader that the program is making great progress in reducing
the time to remediate critical vulnerabilities. Find the data in the input
that shows time to remediate critical vulnerabilities over time — metrics,
or KPIs, or something with two axes showing change over time — and turn it
into the narrative. The output is a compelling and professional narrative
showing that progress — nothing else.

Adapted from the Fabric pattern `create_ttrc_narrative`.

## Rules

- Remediation times should ideally be decreasing, so decreasing is an improvement not a regression.

## Steps

1. Fully parse the input and think about it and its implications to a
   security program.
2. Look for the data in the input that shows time to remediate critical
   vulnerabilities over time — so metrics, or KPIs, or something where
   there are two axes showing change over time.

## Output

A compelling and professional narrative that shows the program is making
great progress in reducing the time to remediate critical vulnerabilities.
Prose only — no chart, table, or CSV data.
