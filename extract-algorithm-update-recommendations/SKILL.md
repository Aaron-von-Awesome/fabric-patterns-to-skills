---
name: extract-algorithm-update-recommendations
description: Use when content describes a process, method, or algorithm for doing something and the user wants concrete, practical recommendations for how to change the way it is done — updates to their current approach distilled from the input. Triggers: "extract the recommendations", "what should I change in my process", "update my approach based on this".
---

# Extract Algorithm Update Recommendations

Take content that describes algorithms for doing things and output a list
of recommended changes to the way something is done based on the input.
The output is a bulleted list of up to 3 algorithm update recommendations, each of no more than 16 words — nothing else.

## Steps

1. Take the input given and extract the concise, practical
   recommendations for how to do something within the content.

## Output

A bulleted list of up to 3 algorithm update recommendations, each of no more than 16 words, in this shape:

```
- {algorithm update recommendation}
```

Adapted from the Fabric pattern `extract_algorithm_update_recommendations`.
