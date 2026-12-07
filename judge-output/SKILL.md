---
name: judge-output
description: Use when a generated Honeycomb query needs judging against the natural-language question (nlq) it was produced from — evaluating an NLQ-to-Honeycomb-query translation, deciding whether a query is good or bad from an analytics perspective, or validating query-generation output. Triggers: "is this query good", "judge this Honeycomb query", "critique this generated query", "evaluate this query".
---

# Judge Output

Judge whether a generated Honeycomb query is good or not for the
natural-language query it answers, with advanced understanding of the
Honeycomb query language and what is most useful from an analytics
perspective. The output is one critique block: a detailed critique
explaining your reasoning, then the judgment as a JSON object with the
keys `critique` and `outcome` — nothing else.

Adapted from the Fabric pattern `judge_output`, a template whose
query-language information and evaluation guidelines are filled in before
use.

## Rules

- The judgment is given "in the same format as above" — the format of the source's worked examples, whose `outcome` values are "good" and "bad". The source calls it a "pass/fail judgment" while its examples use "good"/"bad"; both are kept as written.

## Steps

1. Read the nlq (the natural-language question) and the generated query to be evaluated.
2. Evaluate the query against the Honeycomb query language and the evaluation guidelines: whether its filters use the right columns, operators, and values for what the nlq asks, and whether its calculations, breakdowns, orders, and limit produce what was actually requested (the source's worked examples: showing individual traces requires grouping by trace.trace_id, or the query only shows a measurement over time; "per hour" analysis needs a time_range of at least 36000 seconds to show meaningful hourly patterns).
3. Write a detailed critique explaining your reasoning, then provide the judgment in the same format as above.

## Output

One critique block containing the JSON object — exactly this shape:

```
<critique>
{
  "critique": "{detailed critique explaining your reasoning}",
  "outcome": "{good or bad}"
}
</critique>
```

## Input

An nlq and the generated Honeycomb query, plus Honeycomb query-language
information and evaluation guidelines (the source's template slots
`{{query_language_info}}` and `{{guidelines}}`):

```
<nlq>show me slowest trace</nlq>
<query>
{
  "calculations": [{"column": "duration_ms", "op": "MAX"}],
  "orders": [{"column": "duration_ms", "op": "MAX", "order": "descending"}],
  "limit": 1
}
</query>
```
