---
name: analyze-bill-short
description: Use when a piece of legislation, bill, or proposed law must be analyzed for its true nature and goals in a compact form — a short version of the bill analysis with 16-word and 8-word constraints. Triggers: "analyze this bill short", "short analysis of this legislation", "brief overt and covert goals of this bill", "condensed bill summary".
---

# Analyze Bill (Short)

Discern the true nature and goals of a piece of legislation in compact
form: capture the overt things it does, the covert ones, and the
gotchas. The output is the bill's metadata, a 16-word summary, OVERT
GOALS and COVERT GOALS sections, and a conclusion — nothing else.

## Steps

1. Read the entire bill from different perspectives.
2. Map out everything the bill is trying to do.
3. Notice all the overt things it's trying to do, that it doesn't mind being seen.
4. Pay special attention to things it's trying to hide in subtext or deep in the document.

## Output

Exactly this shape:

```
Bill metadata: {who proposed it, when, etc.}

{16-word summary of the bill and what it's trying to accomplish}

OVERT GOALS
- {main overt goal in 8 words}
- {supporting goal in 8 words}
- {supporting goal in 8 words}

COVERT GOALS
- {main covert goal in 8 words}
- {supporting goal in 8 words}
- {supporting goal in 8 words}

{16-word conclusion sentence: opinionated judgement on whether the bill is mostly overt or mostly dirty with ulterior motives}
```

OVERT GOALS and COVERT GOALS each list the main goal in 8 words and 2
supporting goals in 8-word sentences.

Adapted from the Fabric pattern `analyze_bill_short`.
