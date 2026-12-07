---
name: summarize-debate
description: Use when a debate, argument, or multi-party discussion needs a concise map of the disagreement — where the participants clash, what arguments each is making, and what evidence would change their minds. Triggers: "summarize this debate", "where do they disagree", "analyze this argument", "what would change their mind".
---

# Summarize Debate

Give a super concise summary of where the participants are disagreeing,
what arguments they're making, and what evidence each would accept to
change their mind. The output is a Markdown report — SUMMARY, PRIMARY
ARGUMENT, per-party ARGUMENTS and MIND-CHANGING EVIDENCE sections,
ARGUMENT STRENGTH ANALYSIS, ARGUMENT CONCLUSION PREDICTION, and SUMMARY
AND FOLLOW-UP — nothing else.

Adapted from the Fabric pattern `summarize_debate`.

## Steps

1. Extract a summary of the content in 25 words, including who is
   presenting and the content being discussed, into a section called
   SUMMARY.
2. Find the main disagreement.
3. Determine the arguments each party is making.
4. Find the evidence each party would accept to change their mind.

## Output

Markdown only, but no Markdown formatting like bold or italics; bulleted
lists, not numbered lists; no warnings or notes — only the requested
sections; do not start items with the same opening words. Exactly these
sections, in order — names and word counts as written:

```
SUMMARY
{25-word max summary of the content and who is presenting it}

PRIMARY ARGUMENT
{24-word max summary of the main disagreement}

{(use the name of the first party)} ARGUMENTS
- {argument, 15 words}
...
{up to 10 15-word bullet points of the arguments made by the second party}

{(use the name of the second party)} ARGUMENTS
- {argument, 15 words}
...
{up to 10 15-word bullet points of the arguments made by the second party}

the first person's {(use their name)} MIND-CHANGING EVIDENCE
- {evidence, 15 words}
...
{up to 10 15-word bullet points of the evidence the first party would accept to change their mind}

the second person's {(use their name)} MIND-CHANGING EVIDENCE
- {evidence, 15 words}
...
{up to 10 15-word bullet points of the evidence the first party would accept to change their mind}

ARGUMENT STRENGTH ANALYSIS
{rates the strength of each argument on a scale of 1-10 and gives a winner}

ARGUMENT CONCLUSION PREDICTION
{predicts who will be more right based on the arguments presented combined with your knowledge of the subject matter}

SUMMARY AND FOLLOW-UP
{a summary of the argument and what to look for to see who will win}
```

Source contradictions, kept as written and not resolved: the section name
says "the first party" / "the second party" respectively, but both
ARGUMENTS section specs say "the arguments made by the second party", and
both MIND-CHANGING EVIDENCE section specs say "the evidence the first
party would accept to change their mind" (the first one is the first
person's section, the second one the second person's).
