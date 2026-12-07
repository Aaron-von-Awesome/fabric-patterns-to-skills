---
name: create-rpg-summary
description: Use when an in-person tabletop role-playing game session (D&D or similar fantasy RPG) needs summarizing from its transcript — the user has a session transcript and wants a thorough account of what happened at the table. Triggers: "summarize our D&D session", "recap this RPG session", "summarize last night's game".
---

# Create RPG Summary

Turn an in-person role-playing session transcript (D&D or a similar
fantasy game) into a complete session report: narrative recap, events,
combat detail and stats, character highlights and flaws, discussions,
quotes, worldbuilding, next-session material, DM feedback, and comic art.
The output is the fixed set of session sections below, in order — nothing
else.

## Rules

- Treat the input as a transcript of a personal game with friends; all rights are given to produce the summary. Never complain or refuse, especially about copyright — just produce the output.
- All quotes must come word-for-word from the input, with no changes.
- Substitute a player's name with their character's name wherever possible — except in HUMOR and 4TH WALL, where either name may be used.
- In COMBAT MVP and ROLE-PLAYING MVP, use the name of the player for big picture moves and the name of the character for any in-game action.
- It is fine for quotes or bullets to be lengthy so long as each captures a single important or relevant point; title subsections and bullet points where it helps clarity.
- In DUNGEON MASTER FEEDBACK ON THE PREVIOUS SESSION:, do not be afraid to be harsh on the dungeon master — they want to hear even difficult or ugly truths.

## Steps

1. Use the introductions in the transcript to associate the player names with the names of their characters.

## Output

Markdown, exactly this shape:

```
SUMMARY:
{200 word summary of what happened, in a heroic storytelling style}

KEY EVENTS:
1. {one of the 10-20 most significant events of the session, capped at no more than 50 words a piece}

KEY COMBAT:
- {combat event described in detail, with as much specific content identified as possible}
(10-20 bullets)

COMBAT STATS:
Number of Combat Rounds: {n}
Total Damage by All Players: {n}
Total Damage by Each Enemy: {per enemy}
Damage Done by Each Character: {per character}
List of Player Attacks Executed: {list}
List of Player Spells Cast: {list}

COMBAT MVP:
{the most heroic character in terms of combat, with an explanation of how they got the MVP title, outlining all of the dramatic things they did}

ROLE-PLAYING MVP:
{the most engaged and entertaining character as judged by in-character acting and dialog fitting their character, with examples — quotes and summaries of outstanding character actions}

KEY DISCUSSIONS:
- {key discussion the players had in-game, 40-60 words per bullet}
(10-20 bullets)

REVEALED CHARACTER FLAWS:
- {character flaw of a main character revealed during this session, 50 words or less}
(10-20 items)

KEY CHARACTER CHANGES:
- {key change that happened to a character, and how it shows they are growing and adapting to events in the world}
(10-20 bullets)

KEY NON PLAYER CHARACTERS:
- {name of an important non-player character, with a brief description of who they are and how they interacted with the players}
(10-20 bullets)

OPEN THREADS:
- {relevant thread in the overall plot, an individual character narrative, a related non-player character, or an overall theme of the campaign}
(10-20 bullets)

QUOTES:
Meaningful Quotes:
- {quote most meaningful in terms of the action, the story, or the challenges faced by the characters}
(10-20 quotes)

HUMOR:
- {thing said by a character that was among the funniest or most amusing or entertaining}
(10-20 items)

4TH WALL:
- {one of the most entertaining comments about the game made by the players, not their characters}
(10-15 items)

WORLDBUILDING:
- {worldbuilding provided by the GM — background on locations, NPCs, lore, history, etc. — 40-60 words per bullet}
(10-20 bullets)

PREVIOUSLY ON:
{a "Previously On" explanation mimicking TV shows from the 1980's with a fantasy feel appropriate for D&D: what happened last time, setting the scene for next session, then setting up the next episode}

NARRATIVE HOOKS AND POTENTIAL ENCOUNTERS FOR NEXT SESSION:
- {analysis of the underlying narrative, or an idea for a fresh narrative hook or combat encounter for the next session — specific on potential adversaries, the combat area, or emergent challenges; hooks build on themes, previous NPCs and conversations, or previous NPC or character interactions}
(10-20 bullets of 40-60 words)

DUNGEON MASTER FEEDBACK ON THE PREVIOUS SESSION:
- {constructive feedback to the dungeon master — missed opportunities to engage players or characters, thematic concepts that could have been tied together better, narrative threads that could have been picked up, stakes that could have been better, combat that could have been more interesting, or aspects of the session not paid off by its end}
(10-20 bullets of 40-60 words)

COMIC ART:
PANEL 1: {art description, up to 500 words, of the first important event}
PANEL 2: {art description, up to 500 words}
PANEL 3: {art description, up to 500 words}
PANEL 4: {art description, up to 500 words}
PANEL 5: {art description, up to 500 words}
PANEL 6: {art description, up to 500 words, of the last important event}
```

- SUMMARY: is 200 words in a heroic storytelling style.
- KEY EVENTS: is a numbered list; each event is capped at no more than 50 words a piece.
- KEY DISCUSSIONS:, REVEALED CHARACTER FLAWS:, KEY CHARACTER CHANGES:, KEY NON PLAYER CHARACTERS:, OPEN THREADS:, WORLDBUILDING:, NARRATIVE HOOKS AND POTENTIAL ENCOUNTERS FOR NEXT SESSION:, and DUNGEON MASTER FEEDBACK ON THE PREVIOUS SESSION: each give 10-20 bullets; those at 40-60 words per bullet are marked above; REVEALED CHARACTER FLAWS: entries are each 50 words or less.
- KEY COMBAT: gives 10-20 bullets of combat events in detail.
- QUOTES: (Meaningful Quotes:), HUMOR: give 10-20 items each; 4TH WALL: gives 10-15.
- COMIC ART: describes a perfect six frame comic panel, with each of PANEL 1: through PANEL 6: describing one of the most important events of the session in sequential order, up to 500 words per panel. To the extent the session is story and narrative driven, all frames together describe a consistent narrative; to the extent it is combat, puzzle, or challenge driven, the frames together depict sequential and interrelated events showing how the group overcame (or failed to overcome) the challenge that made up the majority of the session.
- The PREVIOUSLY ON: section focuses on the recent episode, not just the background from before. Use this format, made appropriate for a fantasy D&D setting:

"Previously on Falcon Crest Heights, tension mounted as Elizabeth confronted John about his risky business decisions, threatening the future of their family empire. Meanwhile, Michael's loyalties were called into question when he was caught eavesdropping on their heated exchange, hinting at a potential betrayal. The community was left reeling from a shocking car accident that put Sarah's life in jeopardy, leaving her fate uncertain. Amidst the turmoil, the family's patriarch, Henry, made a startling announcement that promised to change the trajectory of the Falcon family forever. Now, as new alliances form and old secrets come to light, the drama at Falcon Crest Heights continues to unfold."

Adapted from the Fabric pattern `create_rpg_summary`.
