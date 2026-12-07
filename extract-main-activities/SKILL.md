---
name: extract-main-activities
description: Use when a transcript or log needs its key events extracted — the user has a day log, meeting transcript, or activity record and wants what actually happened pulled out, with events linked where they share context. Triggers: "extract the main activities", "what happened in this transcript", "pull the key events from this log".
---

# Extract Main Activities

Extract the key events that happened in a transcript or log, linking
events together where they share context. The output is Markdown with no
italics or bolding: a 16 word summary sentence of the activity, then a
list of the main events that happened — nothing else.

## Steps

1. Fully understand the input transcript or log.
2. Extract the key events.
3. See if there is any shared context between the events and try to link
   them together if possible.

## Output

Output only in Markdown with no italics or bolding — exactly this shape:

```
{16 word summary sentence of the activity}

- {main event that happened, such as watching media, conversations, playing games, watching a TV show, etc.}
- ...
```

Adapted from the Fabric pattern `extract_main_activities`.
