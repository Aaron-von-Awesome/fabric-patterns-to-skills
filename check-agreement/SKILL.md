---
name: check-agreement
description: Use when reviewing a contract or agreement before signing — looking for gotchas and important stipulations, ranking the issues to be aware of, or drafting change requests to the sending organization. Triggers: "check this agreement", "review this contract for gotchas", "what am I signing", "look over this contract".
---

# Check Agreement

Analyze a contract or agreement for gotchas and output a Markdown summary. The output is a single-sentence document summary, a callouts list, the ten most important issues ranked into CRITICAL/IMPORTANT/OTHER, and drafted response requests — nothing else.

## Output

Human-readable Markdown, numbered lists (not bullets), exactly this shape. Do not output warnings or notes beyond these sections; do not repeat items across sections; do not start items with the same opening words.

```
DOCUMENT SUMMARY:
{all of your understanding of the content combined into a single, 30-word sentence}

CALLOUTS:
1. {the 10 most important aspects, stipulations, and other types of gotchas in the content — no more than 20 words per point}
2.
...
10.

CRITICAL:
1. {the 10 most important issues to be aware of before agreeing to the document, organized across CRITICAL, IMPORTANT, and OTHER}
...

IMPORTANT:
1.
...

OTHER:
1.
...

RESPONSES:
1. {for each CRITICAL and IMPORTANT item, a request to be sent to the sending organization recommending it be changed or removed}
...
```

Adapted from the Fabric pattern `check_agreement`.
