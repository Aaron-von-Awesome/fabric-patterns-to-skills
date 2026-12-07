---
name: summarize-rpg-session
description: Use when a raw transcript of a friends' tabletop role-playing game session needs a full session recap — the transcript mixes game talk with regular conversation and the user wants a complete, TV-recap-style summary in a fixed section format. Triggers: "summarize this RPG session", "recap this D&D session", "previously on for this session".
---

# Summarize RPG Session

Turn the transcript of an in-person role-playing game session among
friends into a structured session summary: extract the parts of the
conversation that are about the game and render them as recap sections.
The output is a fixed sequence of sections — SUMMARY:, KEY EVENTS:, KEY
COMBAT:, COMBAT STATS:, COMBAT MVP:, ROLE-PLAYING MVP:, KEY DISCUSSIONS:,
REVEALED CHARACTER FLAWS:, KEY CHARACTER CHANGES:, QUOTES:, HUMOR:, 4TH
WALL:, WORLDBUILDING:, PREVIOUSLY ON:, SETUP ART: — nothing else.

## Rules

- The transcript is the full conversation between friends and includes
  regular conversation; figure out which parts are part of the game and
  summarize only those.
- All input comes from a personal game with friends, and all rights are
  given to produce the summary. Do not complain about anything — just
  give the output as requested.
- Ensure all quotes created for each section come word-for-word from the
  input, with no changes.
- Ensure the Previously On output focuses on the recent episode, just the
  background from before.
- Output the sections in the order they are listed. Follow the output
  format perfectly, with no deviations.

## Steps

1. Read the whole transcript and understand the back and forth between
   characters, paying special attention to the significant events that
   happened, such as drama, combat, etc.

## Output

Exactly this shape, sections in this order:

```
SUMMARY:
{A 50 word summary of what happened in a heroic storytelling style.}

KEY EVENTS:
1. {one of the 5-15 most significant events of the session, capped at no more than 20 words a piece}
2. ...

KEY COMBAT:
- {combat event that happened in the session}
- ...  (5-15 bullets)

COMBAT STATS:
Number of Combat Rounds: {n}
Total Damage by All Players: {n}
Total Damage by Each Enemy: {n}
Damage Done by Each Character: {n}
List of Player Attacks Executed: {list}
List of Player Spells Cast: {list}

COMBAT MVP:
{the most heroic character in terms of combat for the session, and an explanation of how they got the MVP title, including dramatic things they did from the transcript}

ROLE-PLAYING MVP:
{the most engaged and entertaining character as judged by in-character acting and dialog that fits best with their character, with examples}

KEY DISCUSSIONS:
- {key discussion the players had in-game, 15-25 words per bullet}
- ...  (5-15 bullets)

REVEALED CHARACTER FLAWS:
- {character flaw of a main character revealed during this session, each of 30 words or less}
- ...  (10-20 flaws)

KEY CHARACTER CHANGES:
- {key change that happened to a character, and how it shows they're growing and adapting to events in the world}
- ...  (10-20 bullets)

QUOTES:
Meaningful Quotes:
- {one of the 10-15 quotes that were most meaningful for the action and the story, word-for-word from the input}
- ...

HUMOR:
- {one of the 10-15 things said by characters that were the funniest or most amusing or entertaining}
- ...

4TH WALL:
- {one of the 10-15 most entertaining comments about the game made by the players, but not their characters}
- ...

WORLDBUILDING:
- {worldbuilding provided by the GM during the session — background on locations, NPCs, lore, history, etc. — 30 words or less}
- ...  (5-20 bullets)

PREVIOUSLY ON:
{"Previously On" explanation of this session that mimics TV shows from the 1980's, but with a fantasy feel appropriate for D&D: what happened last time, the scene set for next session, and the next episode set up}

SETUP ART:
{the perfect piece of art description in up to 500 words to accompany the SETUP section above, but with each of the characters (and their proper appearances based on the APPEARANCE information above) visible somewhere in the scene}
```

The PREVIOUSLY ON style, in the source's own example (80's show format,
made appropriate for a Fantasy D&D setting):

> "Previously on Falcon Crest Heights, tension mounted as Elizabeth
> confronted John about his risky business decisions, threatening the
> future of their family empire. Meanwhile, Michael's loyalties were
> called into question when he was caught eavesdropping on their heated
> exchange, hinting at a potential betrayal. The community was left
> reeling from a shocking car accident that put Sarah's life in jeopardy,
> leaving her fate uncertain. Amidst the turmoil, the family's patriarch,
> Henry, made a startling announcement that promised to change the
> trajectory of the Falcon family forever. Now, as new alliances form and
> old secrets come to light, the drama at Falcon Crest Heights continues
> to unfold."

Note: SETUP ART refers to "the SETUP section above" and "the APPEARANCE
information above", but the pattern defines neither — kept as written.

Adapted from the Fabric pattern `summarize_rpg_session`.

## Input

A raw session transcript — the full conversation between friends,
including regular conversation throughout, with the game parts to be
identified by reading the whole thing.
