---
name: apply-ul-tags
description: Use when tagging or labeling content against the fixed UL tag taxonomy (future, politics, cybersecurity, ai, technology, ...) — classifying a post, article, or other piece of content for a tags-based JSON parsing pipeline, or deciding which topical tags a piece of content is significantly about. Triggers: "tag this post", "apply the UL tags", "label this content", "which tags apply to this".
---

# Apply UL Tags

Read the content and determine which of the fixed tags significantly apply to it. The output is a JSON object called `tags` listing the applicable tag names — nothing else.

## Rules

- Multiple tags may apply — that is expected: this is tags, not categories.
- Nested or potentially conflicted tags are evaluated separately: all AI posts also get `technology`, but not all technology posts get `ai`.
- Be conservative: if content is only tangentially related to a tag, do not include it.

## Steps

1. Deeply understand the content and its themes, categories, and topics.
2. Evaluate the tag list below.
3. Determine which tags significantly apply to the content.
4. Output the `tags` JSON object.

## Output

Only the JSON object itself — no ```json format indicator, nothing else — designed to be used as part of a JSON parsing pipeline. Tag names come from this fixed list, each applied if the content is significantly about its topic:

- **future** - Posts about the future, predictions, emerging trends
- **politics** - Political topics, elections, governance, policy
- **cybersecurity** - Security, hacking, vulnerabilities, infosec
- **books** - Book reviews, reading lists, literature
- **society** - Social issues, cultural observations, human behavior
- **science** - Scientific topics, research, discoveries
- **philosophy** - Philosophical discussions, ethics, meaning
- **nationalsecurity** - Defense, intelligence, geopolitics
- **ai** - Artificial intelligence, machine learning, automation
- **culture** - Cultural commentary, trends, observations
- **personal** - Personal stories, experiences, reflections
- **innovation** - New ideas, inventions, breakthroughs
- **business** - Business, entrepreneurship, economics
- **meaning** - Purpose, existential topics, life meaning
- **technology** - General tech topics, tools, gadgets
- **ethics** - Moral questions, ethical dilemmas
- **productivity** - Efficiency, time management, workflows
- **writing** - Writing craft, process, tips
- **creativity** - Creative process, artistic expression
- **tutorial** - Technical or non-technical guides, how-tos

Exactly this shape:

```
{"tags": ["{tag}", "{tag}"]}
```

Adapted from the Fabric pattern `apply_ul_tags`.
