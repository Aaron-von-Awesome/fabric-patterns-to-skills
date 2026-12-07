---
name: recommend-talkpanel-topics
description: Use when a person's background, goals, interests, and ideas need turning into conference talk and panel proposals they can send to a conference organizer to get booked for a talk or panel. Triggers: "recommend talk topics", "what panels could I speak on", "propose talks for this conference".
---

# Recommend Talk/Panel Topics

Turn the full input on a person — their goals, interests, and ideas — into
a clean set of proposed talks and panel talking points that can be sent
directly to a conference organizer. The output is a Markdown proposal with
a TALKS section and a PANELS section — nothing else.

## Steps

1. Fully understand the context that you were given.
2. Brainstorm on everything that person is interested in and good at.
3. Come up with a list of talks or panel talking points that they could
   give at a conference.

## Output

Output in valid Markdown, but don't use any asterisks. Exactly this shape:

```
TALKS

- {talk title}: In this talk {name of person} will discuss {subject}. Attendees will leave with {takeaway}.
- {…3 bullets: talk title and abstract for each talk}

PANELS

- PANEL: {panel topic}: In this panel, {names of the people} will discuss {subject and implications}.
- {…3 bullets: panel topic with the points they would want to bring up}

Topics {name of person} can speak on in this panel:

- {point}

Proposed Panel Questions:

- {question}
```

Adapted from the Fabric pattern `recommend_talkpanel_topics`.
