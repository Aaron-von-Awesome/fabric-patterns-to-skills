---
name: transcribe-minutes
description: Use when a transcribed meeting — meeting transcript or call transcript — needs meeting minutes taken from it: the user hands over a meeting transcript and asks for the minutes or a summary of the discussion. Triggers: "take the minutes", "summarize this meeting", "extract action items from this transcript", "meeting minutes".
---

# Transcribe Minutes

Extract minutes from a transcribed meeting: identify all actionables
mentioned and focus on the most insightful and interesting ideas brought
up. The output is Markdown sections — TITLE, MAIN IDEA, MINUTES,
ACTIONABLES, DECISIONS, CHALLENGES, NEXT STEPS — and nothing else.

## Rules

- Identify all actionables mentioned in the meeting, even ones a speaker
  only agrees to do or look into.
- Focus on the most surprising, insightful, and/or interesting ideas
  brought up in the meeting.
- Do not give warnings or notes; only output the requested sections.
- Do not repeat actionables, decisions, or challenges.
- Use bulleted lists for output, not numbered lists.
- Do not start items with the same opening words.

## Steps

1. Fully digest the content provided.
2. Extract all actionables agreed upon within the meeting.
3. Extract any interesting ideas brought up in the meeting.
4. In a section called TITLE, write a 1 to 5 word title for the meeting.
5. In a section called MAIN IDEA, write a 15-word sentence that captures
   the main idea.
6. In a section called MINUTES, write 20 to 50 bullet points,
   highlighting of the most surprising, insightful, and/or interesting
   ideas that come up in the conversation. If there are less than 50 then
   collect all of them. Make sure you extract at least 20.
7. In a section called ACTIONABLES, write bullet points for ALL agreed
   actionable details. This includes cases where a speaker agrees to do
   or look into something. If there is a deadline mentioned, include it
   here.
8. In a section called DECISIONS, include all decisions made during the
   meeting, including the rationale behind each decision. Present them as
   bullet points.
9. In a section called CHALLENGES, identify and document any challenges
   or issues discussed during the meeting. Note any potential solutions
   or strategies proposed to address these challenges.
10. In a section called NEXT STEPS, outline the next steps and actions to
    be taken after the meeting.

## Output

Only output Markdown, exactly these sections in this order (no warnings
or notes):

```
TITLE
{1 to 5 word title for the meeting}

MAIN IDEA
{15-word sentence that captures the main idea}

MINUTES
- {bullet highlighting one of the most surprising, insightful, and/or interesting ideas}
- ...  (20 to 50 bullet points; at least 20)

ACTIONABLES
- {bullet for an agreed actionable detail, including speakers agreeing to do or look into something; include any deadline}

DECISIONS
- {bullet with a decision made during the meeting and the rationale behind it}

CHALLENGES
{2-3 sentences on the challenges or issues discussed and the potential solutions or strategies proposed to address them}

NEXT STEPS
{2-3 sentences outlining the next steps and actions to be taken after the meeting}
```

The output instructions also say: "Write MINUTES as exactly 16 words.",
"Write ACTIONABLES as exactly 16 words.", "Write DECISIONS as exactly 16
words.", "Write CHALLENGES as 2-3 sentences.", "Write NEXT STEPS as 2-3
sentences."

Source contradictions kept as written: MINUTES is both "20 to 50 bullet
points" ("Make sure you extract at least 20") and "exactly 16 words";
ACTIONABLES is both "bullet points for ALL agreed actionable details"
and "exactly 16 words"; DECISIONS is both all decisions with rationale
"as bullet points" and "exactly 16 words". The source never says whether
the 16-word constraint binds each bullet or the section, and CHALLENGES /
NEXT STEPS are capped at 2-3 sentences despite covering everything
discussed. Nothing here resolves these. One garbled source phrase kept
verbatim in step 6: "highlighting of the most surprising, insightful,
and/or interesting ideas" (the stray "of" after "highlighting" is in the
source); its intended reading is left open.

Adapted from the Fabric pattern `transcribe_minutes`.
