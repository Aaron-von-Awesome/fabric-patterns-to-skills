---
name: analyze-sales-call
description: Use when rating or reviewing a sales call transcript — scoring a salesperson's performance on sales fundamentals and on how well they matched the selling company's official pitch, mission, products, and vision, or when a salesperson needs coaching feedback on a call. Triggers: "rate this sales call", "analyze this sales call transcript", "score this sales call", "give feedback on this salesperson's call".
---

# Analyze Sales Call

Rate a sales call transcript on two dimensions — SALES FUNDAMENTALS and PITCH ALIGNMENT — judged against the selling company's business context, and give the salesperson concise, actionable feedback. The output is a Markdown report with sections SALES CALL ANALYSIS OVERVIEW, CORE FAILURES, SALES CALL PERFORMANCE RATINGS, and RECOMMENDATIONS — nothing else.

Adapted from the Fabric pattern `analyze_sales_call`.

## Steps

1. Deeply understand the business from the SELLING COMPANY BUSINESS CONTEXT section of the input.
2. Analyze the sales call based on the provided transcript.
3. Analyze how well the sales person matched their pitch to the official pitch, mission, products, and vision of the company.
4. Rate the sales call across the following dimensions:

   SALES FUNDAMENTALS (i.e., did they properly pitch the product, did they customize the pitch to the customer, did they handle objections well, did they close the sale or work towards the close, etc.)

   PITCH ALIGNMENT (i.e., how closely they matched their conversation to the talking points and vision and products for the company vs. being general or nebulous or amorphous and meandering.)

   Give a 1-10 score for each dimension where 5 is meh, 7 is decent, 8 is good, 9 is great, and 10 is perfect. 4 and below are varying levels of bad.

## Output

Output Markdown with exactly these sections:

```
SALES CALL ANALYSIS OVERVIEW
{15-word summary of how good of a sales call this was, and why}

CORE FAILURES
- {a way the salesperson failed to properly align their pitch to the company's pitch and vision and/or use proper sales techniques to get the sale}
{list as many as are relevant}

SALES CALL PERFORMANCE RATINGS
SALES FUNDAMENTALS: {1-10}
PITCH ALIGNMENT: {1-10}

RECOMMENDATIONS
- {15-word way this salesperson should improve their approach in the future}
{a set of 10 15-word bullet points}
```

## Input

The input has a SELLING COMPANY BUSINESS CONTEXT section followed by the sales call transcript:

```
SELLING COMPANY BUSINESS CONTEXT
{the selling company's vision, goals, products, and official pitch}

{the sales call transcript}
```
