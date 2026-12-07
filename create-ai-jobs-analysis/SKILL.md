---
name: create-ai-jobs-analysis
description: Use when assessing how AI and automation will affect jobs — which job categories are safest or most vulnerable to automation, timelines of automation risk, what makes a person resilient or anti-fragile to AI, or how to stay employable — often grounded in an analyst jobs report. Triggers: "which jobs are safe from AI", "analyze this jobs report", "AI impact on jobs", "how do I make myself automation-proof".
---

# AI Jobs Analysis

Analyze the effect of AI and automation on jobs, drawing on knowledge of human history, industrial revolutions, and human capabilities, and use the submitted jobs report for its report points. The output is six analysis sections — SUMMARY ANALYSIS, REPORT ANALYSIS, JOB CATEGORY ANALYSIS, TIMELINE ANALYSIS, PERSONAL ATTRIBUTES ANALYSIS, RECOMMENDATIONS — with a 25-word sentence and 15-word bullets — nothing else.

Adapted from the Fabric pattern `create_ai_jobs_analysis`.

## Steps

1. Using your knowledge of human history and industrial revolutions and human capabilities, determine which categories of work will be most affected by automation.
2. Determine which categories of work will be least affected by automation.
3. Determine which attributes of a person will make them most resilient to automation.
4. Determine which attributes of a person can actually make them anti-fragile to automation, i.e., people who will thrive in the world of AI.

## Output

Six sections, in this order, each named exactly as shown:

```
SUMMARY ANALYSIS
{a 25-word sentence describing the goal of this analysis}

REPORT ANALYSIS
- {15-word bullet points capturing the main points of the submitted report}

JOB CATEGORY ANALYSIS
{a 5-level breakdown of the categories of jobs that will be most affected by automation, going from Resilient to Vulnerable}

TIMELINE ANALYSIS
- {15-word bullets giving the likely timelines for when these job categories will face the most risk}

PERSONAL ATTRIBUTES ANALYSIS
- {15-word bullets on the attributes of a person that will make them most resilient to automation}

RECOMMENDATIONS
- {15-word bullets on how a person can make themselves most resilient to automation}
```

## Input

A jobs report or analysis (e.g. from an analyst company) — its main points are captured in REPORT ANALYSIS.
