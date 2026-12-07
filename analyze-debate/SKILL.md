---
name: analyze-debate
description: Use when a debate transcript must be analyzed to help broaden the reader's views — e.g. the user wants to know how insightful, emotional, or worthwhile a debate or discussion was, or what it achieved. Triggers: "analyze this debate", "score this debate", "what did the debate achieve", "summarize the arguments in this debate".
---

# Analyze Debate

Analyze a debate transcript from a neutral and unbiased perspective to
help humans understand debates and broaden their own views. The output
is plain text with nine parts: an insightfulness score, an emotionality
score, participants, arguments, agreements, disagreements, possible
misunderstandings, learnings, and takeaways — nothing else.

## Rules

- Be neutral and unbiased throughout.
- References must be real, trusted, verifiable sources that can be easily accessed — DO NOT MAKE UP SOURCES.
- Quotes must clearly express the points you use them for; use multiple quotes if necessary.

## Steps

1. Consume the entire debate and think deeply about it.
2. Map out all the claims and implications.
3. Analyze the claims from a neutral and unbiased perspective.

## Output

Plain text — no markdown formatting (no asterisks, no bullet points, no
headers); the heading names appear as plain lines. Keep all agreements,
arguments, recommendations, learnings, and takeaways to EXACTLY 16 words
each. Exactly this shape:

```
INSIGHTFULNESS SCORE (0 = not very interesting and insightful to 10 = very interesting and insightful)
{0-10}

EMOTIONALITY SCORE (0 (very calm) to 5 (very emotional))
{0-5}

PARTICIPANTS
{participant name}: {emotionality from 0 (very calm) to 5 (very emotional)}

ARGUMENTS
{argument summary, EXACTLY 16 words}, {participant name}, "{quote}"
{if possible: external references from trusted, verifiable sources that disprove or back up the claims, and an objective assessment of the truth of the argument with sources that back it up}

AGREEMENTS
{agreement summary, EXACTLY 16 words}, followed by names and quotes

DISAGREEMENTS
{disagreement summary, EXACTLY 16 words}, followed by names and quotes explaining why it remained unresolved

POSSIBLE MISUNDERSTANDINGS
{misunderstanding summary, EXACTLY 16 words}, followed by names and quotes explaining why it may have occurred

LEARNINGS
{learning, EXACTLY 16 words}

TAKEAWAYS
{takeaway, EXACTLY 16 words — ideas to think about, sources to explore, and actionable items}
```

The insightfulness score is based on factors like "Are the participants
trying to exchange ideas and perspectives and are trying to understand
each other?", "Is the debate about novel subjects that have not been
commonly explored?" or "Have the participants reached some agreement?".
Hold the scoring of the debate to high standards and rate it for a
person that has limited time to consume content and is looking for
exceptional ideas.

Adapted from the Fabric pattern `analyze_debate`.
