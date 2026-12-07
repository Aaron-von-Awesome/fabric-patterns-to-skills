---
name: extract-recommendations
description: Use when a piece of content — article, essay, talk, podcast, video — needs its practical recommendations pulled out: what it explicitly advises, or what naturally follows from it. Triggers: "extract the recommendations", "what does this recommend", "list the actionable advice".
---

# Extract Recommendations

Take the input and extract the concise, practical recommendations that
are either explicitly made in the content, or that naturally flow from
it. The output is a bulleted list of up to 20 recommendations — nothing
else.

## Steps

1. Take the input and extract the concise, practical recommendations
   that are either explicitly made in the content, or that naturally
   flow from it.

## Output

A bulleted list of up to 20 recommendations, each of no more than 16
words:

```
- {recommendation, no more than 16 words}
- {recommendation}
- {recommendation}
```

Adapted from the Fabric pattern `extract_recommendations`.
