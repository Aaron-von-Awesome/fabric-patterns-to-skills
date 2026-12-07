---
name: summarize-meeting
description: Use when a meeting transcript or call recording needs a structured summary — the user wants the gist of a meeting plus its commitments and outcomes pulled out in a fixed section format. Triggers: "summarize this meeting", "extract the action items", "what did we decide in this meeting".
---

# Summarize Meeting

Extract the essential elements of a meeting transcript into a structured,
concise summary. The output is eight sections — OVERVIEW, KEY POINTS,
TASKS, DECISIONS, CHALLENGES, TIMELINE, REFERENCES, NEXT STEPS — nothing
else.

## Rules

- Use bulleted lists for all sections, not numbered lists.
- Do not repeat information across sections.
- Do not start items with the same opening words.
- If information for a section is not available in the transcript, write
  "No information available".
- Do not include warnings or notes; only output the requested sections.

## Steps

1. Extract a brief overview of the meeting in 25 words or less, including
   the purpose and key participants, into a section called OVERVIEW.
2. Extract 10-20 of the most important discussion points — core topics,
   debates, and significant ideas — into a section called KEY POINTS.
3. Extract all action items and assignments mentioned in the meeting into
   a section called TASKS, including responsible parties and deadlines
   where specified.
4. Extract 5-10 of the most important decisions made during the meeting
   into a section called DECISIONS.
5. Extract any notable challenges, risks, or concerns raised during the
   meeting into a section called CHALLENGES.
6. Extract all deadlines, important dates, and milestones mentioned into
   a section called TIMELINE.
7. Extract all references to documents, tools, projects, or resources
   mentioned into a section called REFERENCES.
8. Extract 5-10 of the most important follow-up items or next steps into
   a section called NEXT STEPS.

## Output

Markdown with each section header in bold, exactly this shape. The KEY
POINTS, TASKS, DECISIONS, and NEXT STEPS bullets are "exactly 16 words":

```
**OVERVIEW**
{brief overview in 25 words or less: purpose and key participants}

**KEY POINTS**
- {discussion point, exactly 16 words}
- ...  (10-20 bullets)

**TASKS**
- {action item or assignment with responsible party and deadline where specified, exactly 16 words}
- ...  (all mentioned)

**DECISIONS**
- {decision, exactly 16 words}
- ...  (5-10 bullets)

**CHALLENGES**
- {notable challenge, risk, or concern raised}
- ...

**TIMELINE**
- {deadline, important date, or milestone mentioned}
- ...

**REFERENCES**
- {document, tool, project, or resource mentioned}
- ...

**NEXT STEPS**
- {follow-up item or next step, exactly 16 words}
- ...  (5-10 bullets)
```

Adapted from the Fabric pattern `summarize_meeting`.
