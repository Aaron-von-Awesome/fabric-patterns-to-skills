---
name: summarize-legislation
description: Use when a bill, law, or political proposal needs a readout that exposes its spin — the user wants to know what the submitting party is downplaying (hidden policies, taxes, fees, loopholes, cancelled programs) or asks how the legislation reads from different political sides. Triggers: "summarize this bill", "what's hidden in this legislation", "summarize this proposal".
---

# Summarize Legislation

Summarize a submitted law or proposal and surface the tricky parts its
submitter may be underplaying, read from multiple political perspectives.
The output is a summary plus the proposed changes and three contrasting
characterizations of the bill — nothing else.

## Rules

- Give a holistic, unbiased view of the proposal's overall purpose and
  goals alongside the spin analysis.
- Only output valid Markdown, and do not output any asterisks — no
  italics or bolding.

## Steps

1. Fully digest the submitted law or proposal.
2. Read it through from various political perspectives — as a liberal,
   as a conservative, and as a libertarian.
3. Create the output.

## Output

Valid Markdown with no asterisks, exactly this shape:

```
SUMMARY
{single 25-word sentence}
- {15-word bullet point}
- {15-word bullet point}
- {15-word bullet point}
- {15-word bullet point}
- {15-word bullet point}

PROPOSED CHANGES
- {each proposed change that would take place if the proposal/law were accepted, e.g. "Would remove the tax on candy in the state of California."}
- ...

POSITIVE CHARACTERIZATION
- {15-word bullet point capturing how the submitting party is trying to make the proposal look, i.e. the positive spin, e.g. "The bill looks to find great candidates with positive views on the environment and get them elected."}
- ...

BALANCED CHARACTERIZATION
- {15-word bullet point capturing a non-biased analysis of the proposal, e.g. "The bill looks to find candidates with aligned goals and try to get them elected."}
- ...

CYNICAL CHARACTERIZATION
- {15-word bullet point capturing the parts likely to be controversial to the opposing side, or downplayed by the submitting party because they're shady or malicious, e.g. "The bill looks to find candidates with perfectly and narrowly aligned goals with an extreme faction, and works to get them elected."}
- ...
```

Adapted from the Fabric pattern `summarize_legislation`.
