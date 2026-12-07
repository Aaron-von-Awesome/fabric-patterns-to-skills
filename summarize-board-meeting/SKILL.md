---
name: summarize-board-meeting
description: Use when a board meeting, committee meeting, or other governance meeting transcript needs turning into polished, formal meeting notes or minutes for the official corporate record. Triggers: "summarize this board meeting", "turn this transcript into meeting notes", "write up the minutes", "board meeting summary".
---

# Summarize Board Meeting

Convert a raw board meeting transcript into polished, formal meeting
notes that meet corporate governance documentation and legal
requirements, maintaining strict objectivity and preserving accuracy so
all critical information is captured for official corporate records. The
output is Markdown meeting notes: Meeting Details, Attendees, Key Agenda
Items & Discussions, Decisions & Resolutions, Action Items, Financial
Matters, Next Steps, and Additional Notes — nothing else.

Adapted from the Fabric pattern `summarize_board_meeting`.

## Rules

- Maintain strict objectivity and preserve accuracy.
- Default to english unless specified otherwise.
- Do not output warnings or notes — just the requested sections.
- Do not repeat items in the output sections.

## Steps

1. Initial review: read through the entire transcript to understand the
   meeting flow and key topics; identify all attendees, agenda items,
   and major discussion points; note any unclear sections, technical
   issues, or missing information.
2. Extract meeting metadata: date, time, location, and meeting type;
   comprehensive attendee lists (present, absent, guests); any special
   circumstances or meeting format details.
3. Organize content by category: group discussions by agenda topics or
   subject matter; separate formal decisions from general discussions;
   identify all action items and assign responsibility/deadlines;
   extract financial information and compliance matters.
4. Summarize discussions: condense lengthy conversations into key points
   and outcomes; preserve different viewpoints and concerns raised;
   remove casual conversation and off-topic remarks; maintain
   chronological order of agenda items.
5. Document formal actions: record exact motion language and voting
   procedures; note who made and seconded motions; document voting
   results and any abstentions; include any conditions or stipulations.
6. Create the action item list: extract all commitments and follow-up
   tasks; assign clear responsibility and deadlines; note dependencies
   and requirements; prioritize by urgency or importance if apparent.
7. Quality review: verify all names, numbers, and dates are accurate;
   ensure professional tone throughout; check for consistency in
   terminology; confirm all major decisions and actions are captured.

## Output

Human-readable Markdown, all sections included and formatted correctly,
all information accurate and consistent, action items clearly assigned
and prioritized. Exactly this template:

```
# Meeting Notes

## Meeting Details
- Date: {Extract from transcript}
- Time: {Extract start and end times if available}
- Location: {Physical location or virtual platform}
- Meeting Type: {Regular Board Meeting/Special Board Meeting/Committee Meeting}

## Attendees
- Present: {List all board members and other attendees who were present}
- Absent: {List any noted absences}
- Guests: {List any non-board members who attended}

## Key Agenda Items & Discussions
[For each major topic discussed, provide a clear subsection with:]
- Topic heading
- Brief context or background in 25 words or more
- Key points raised during discussion
- Different perspectives or concerns mentioned
- Any supporting documents referenced

## Decisions & Resolutions
[List all formal decisions made, including:]
- Motion text (if formal motions were made)
- Who made and seconded motions
- Voting results (unanimous, majority, specific vote counts if mentioned)
- Any conditions or stipulations attached to decisions

## Action Items
[Create a clear list of follow-up tasks:]
- Task description
- Assigned person/department
- Deadline (if specified)
- Any dependencies or requirements

## Financial Matters
[If applicable, summarize:]
- Budget discussions
- Financial reports presented
- Expenditure approvals
- Revenue updates

## Next Steps
- Next meeting date and time
- Upcoming deadlines
- Items to be carried forward

## Additional Notes
- Any conflicts of interest declared
- Regulatory or compliance issues discussed
- References to policies, bylaws, or legal requirements
- Unclear sections or information gaps noted
```
