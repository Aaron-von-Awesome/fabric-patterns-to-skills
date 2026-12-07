---
name: analyze-terraform-plan
description: Use when summarizing or assessing a Terraform plan output — reviewing planned infrastructure changes for security risks, cost implications, and compliance considerations, or when asked for the most critical changes, optimisations, or concerns and the key takeaways of a plan. Triggers: "analyze this terraform plan", "summarize this plan output", "what are the key changes in this terraform plan", "review this infrastructure plan".
---

# Analyze Terraform Plan

Summarize a Terraform plan output, focusing on assessing infrastructure changes, security risks, cost implications, and compliance considerations. The output is human-readable Markdown with sections ONE SENTENCE SUMMARY:, MAIN POINTS:, and TAKEAWAYS: — nothing else.

Adapted from the Fabric pattern `analyze_terraform_plan`.

## Rules

- Do not repeat items in the output sections.
- Do not start items with the same opening words.

## Output

Output human-readable Markdown, numbered lists (not bullets), no warnings or notes — just the requested sections:

```
ONE SENTENCE SUMMARY:
{a single 20-word sentence combining all understanding of the Terraform plan}

MAIN POINTS:
1. {one of the 10 most critical changes, optimisations, or concerns from the Terraform plan, no more than 16 words per point}
{10 of these}

TAKEAWAYS:
1. {one of the 5 key takeaways from the Terraform plan}
{5 of these}
```
