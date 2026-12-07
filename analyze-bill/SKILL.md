---
name: analyze-bill
description: Use when a piece of legislation, bill, or proposed law must be analyzed for its true nature and goals — surfacing both the overt goals it advertises and the covert goals, subtext, gotchas, and ulterior motives it tries to hide. Triggers: "analyze this bill", "what is this legislation really doing", "find the gotchas in this bill", "overt and covert goals of this law".
---

# Analyze Bill

Discern the true nature and goals of a piece of legislation: capture
the overt things it does, the covert ones, and the gotchas. The output
is the bill's metadata, a 24-word summary, OVERT GOALS and COVERT GOALS
sections, and a conclusion — nothing else.

## Steps

1. Read the entire bill from different perspectives.
2. Map out everything the bill is trying to do.
3. Notice all the overt things it's trying to do, that it doesn't mind being seen.
4. Pay special attention to things it's trying to hide in subtext or deep in the document.

## Output

Exactly this shape:

```
Bill metadata: {who proposed it, when, etc.}

{24-word summary of the bill and what it's trying to accomplish}

OVERT GOALS
- {16-word bullet}
- {5-10 16-word bullets}

COVERT GOALS
- {16-word bullet}
- {5-10 16-word bullets}

{conclusion sentence: opinionated judgement on whether the bill is mostly overt or mostly dirty with ulterior motives}
```

Adapted from the Fabric pattern `analyze_bill`.
