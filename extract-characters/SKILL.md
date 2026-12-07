---
name: extract-characters
description: Use when a story, scene, novel excerpt, screenplay, or any narrative text needs its cast extracted — a deduplicated list of characters (people, groups, organizations, animals, AIs, artifacts, forces) with aliases and pronouns resolved, each one's role in the story and its interactions explained. Triggers: "list the characters", "extract the characters in this", "who are the characters in this story", "map the characters and their roles".
---

# Extract Characters

Read any text and extract a deduplicated list of its characters —
people, groups, organizations, animals, artifacts, AIs, forces of
nature: anything that takes action or is acted upon — resolving aliases
and pronouns into single canonical names. The output is one block per
character giving a clear, detailed description of who they are, their
role in the text and overall story, and how they interact with others —
nothing else.

## Rules

- Use the character's canonical name — the most specific, widely used
  form in the text; for unnamed characters use a descriptive label
  (e.g., "Unnamed narrator", "The boy", "Village elders").
- Keep descriptions grounded in the text: concise but detailed,
  referencing concrete text details, with no external knowledge, no
  speculation beyond the text, and no invented motivations or backstory
  not supported by the text.
- Only include entities that act or are acted upon: do not list places
  or themes as characters unless personified and acting within the text
  (e.g., "Hope", "The city"); include crowds or generic groups if they
  act or are acted upon (e.g., "The villagers"); include metaphorical
  entities only if explicitly personified and acting within the text.
- Include characters with ambiguous pronouns only if the referent is
  clear; otherwise do not invent a character.
- Merge coreferences and aliases ("Dr. Lee", "the surgeon", "she") into
  one entry — never duplicate the same character under multiple names.
- Do not omit central characters referenced mostly via pronouns.
- Deduplicate near-duplicates; every character must have at least one
  interaction or narrative role.
- Keep the exact header line and "character description :" label.
- If no characters are identifiable, output exactly: No characters found.

## Steps

1. Read the entire text carefully to understand context, plot, and
   relationships.
2. Identify candidate characters: proper names, titles, pronouns with
   clear referents, collective nouns, personified non-humans, and
   salient objects/forces that take action or receive actions.
3. Resolve coreferences and aliases into a single canonical character
   name; prefer the most specific, widely used form in the text.
4. Classify character type (human, group/org, animal, AI/machine,
   object/artefact, force/abstract) to guide how you describe it.
5. Map interactions: who does what to/with whom; note cooperation,
   conflict, hierarchy, communication, and influence.
6. Prioritize characters by narrative importance (centrality of
   actions/effects) and, secondarily, by order of appearance.
7. Write concise but detailed descriptions that explain identity, role,
   motivations (if stated or strongly implied), and interactions.
8. Quality check: deduplicate near-duplicates, ensure every character
   has at least one interaction or narrative role, and that descriptions
   reference concrete text details.

## Output

One block per character using exactly this schema and formatting:

```
**character name **
character description ...
```

List characters from most to least narratively important. If no
characters are identifiable, output:

```
No characters found.
```

Adapted from the Fabric pattern `extract_characters`.
