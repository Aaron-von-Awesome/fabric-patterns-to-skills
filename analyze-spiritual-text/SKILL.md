---
name: analyze-spiritual-text
description: Use when analyzing a spiritual or religious text — surfacing its most surprising or strange claims, or comparing its tenets and claims against the King James Bible with verbatim examples from both texts (e.g. evaluating scripture, channeled material, or doctrinal writing). Triggers: "analyze this spiritual text", "compare this text to the King James Bible", "what are the strange claims in this text", "contrast this text with scripture".
---

# Analyze Spiritual Text

Analyze a spiritual text: describe its most surprising and strange claims, then show how its tenets and claims differ from the King James Bible, backing each difference with verbatim examples from both texts. The output is a Markdown report with sections CLAIMS: and DIFFERENCES FROM THE KING JAMES BIBLE — nothing else.

Adapted from the Fabric pattern `analyze_spiritual_text`.

## Output

Output human-readable Markdown with exactly these sections:

```
CLAIMS:
- {20-word bullet describing one of the most surprising and strange claims made by this particular text}
{10-50 of these}

DIFFERENCES FROM THE KING JAMES BIBLE
- {20-word bullet on how the tenets and claims in this text are different from the King James Bible}
{1-3 verbatim examples from the KING JAMES BIBLE}
{the corresponding text from the submitted text}
{10-50 of these}
```

Put the examples under each item, not in a separate section. For each example, give text from the KING JAMES BIBLE, and then text from the given text, in order to show the contrast. Do not output warnings or notes — just the requested sections.
