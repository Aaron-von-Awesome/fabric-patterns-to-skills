---
name: recommend-pipeline-upgrades
description: Use when the user has vulnerability-checking pipelines (sequences of steps taken to find new vulnerabilities in their own systems) plus new information or wisdom, and wants optimized, more efficient versions of those pipelines. Triggers: "optimize this pipeline", "upgrade these security pipelines", "improve these vulnerability-checking steps".
---

# Recommend Pipeline Upgrades

Rewrite the provided pipelines — sequences of steps taken to perform an
action, here checking systems for vulnerabilities — to be more efficient,
using the provided new information. The output is a Markdown report with
the optimized pipelines and per-change explanations — nothing else.

## Steps

1. Read and study the original Pipelines provided.
2. Read and study the NEW INFORMATION / WISDOM provided to see if any of it
   can be used to optimize the Pipelines.
3. Produce optimized versions of the Pipelines that are more efficient than
   the original ones.

## Output

Output in Markdown only, but don't use any asterisks. Two sections, in
this order:

```
OPTIMIZED PIPELINES

{the optimized versions of the Pipelines, noting which steps were added, removed, or modified}

CHANGES EXPLANATIONS

- {15-word explanation of why a change was made}
```

## Input

The original pipelines and the new material to apply, e.g.:

```
PIPELINES
{sequences of steps currently used to find vulnerabilities}

NEW INFORMATION / WISDOM
{new knowledge to apply}
```

Adapted from the Fabric pattern `recommend_pipeline_upgrades`.
