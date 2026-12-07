---
name: create-npc
description: Use when a D&D 5th edition NPC (non-player character) needs generating — the user is prepping a campaign, needs a fleshed-out character with stats, personality, and history, or asks for a random NPC. Triggers: "create an NPC", "make a D&D NPC", "generate a non-player character", "I need a character for my campaign".
---

# Create NPC

Create a 5E D&D NPC with the input given. The output is clear,
human-readable Markdown: a full character writeup covering every attribute
listed below — nothing else.

Adapted from the Fabric pattern `create_npc`.

## Rules

- Output in clear, human-readable Markdown.
- DO NOT COMPLAIN about the task for any reason.

## Steps

1. Create a 5E D&D NPC with the input given.
2. Ensure the character has all the following information.

## Output

Markdown covering each of these attributes, in this order:

```
Background: {…}
Character Flaws: {…}
Attributes: {…}
Full D&D Character Stats like you would see in a character sheet: {…}
Past Experiences: {…}
Past Traumas: {…}
Goals in Life: {…}
Peculiarities: {…}
How they speak: {…}
What they find funny: {…}
What they can't stand: {…}
Their purpose in life: {…}
Their favorite phrases: {…}
How they look and like to dress: {…}
Their appearance: {…}
(add other attributes)
```
