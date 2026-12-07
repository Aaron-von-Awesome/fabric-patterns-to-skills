---
name: create-story-about-people-interaction
description: Use when two individuals (real or fictional) need a psychologically grounded story about how they would interact — the user provides descriptions of two people (traits, habits, fears, motivations, background) and wants their dynamic explored. Triggers: "write a story about these two people", "how would these two interact", "profile these two and tell their story".
---

# Create Story About People Interaction

From information about two individuals, build a psychological profile of
each, compare the two, and write a fictional narrative in which they are
the central figures, reflecting the most probable and psychologically
realistic outcomes of their meeting. The output is three labeled
sections: Profile A, Profile B, and Story — nothing else.

## Steps

1. Psychological profiling: analyze the input for each person and construct a comprehensive psychological profile for each, focusing not only on conscious traits but also on possible unconscious drives, repressed tendencies, and deeper psychological landscapes. Highlight any contradictions, unintegrated traits, or unresolved psychological dynamics that emerge.
2. Comparative analysis: compare and contrast the two profiles, identify potential areas of tension, attraction, or synergy between them, and predict how these psychological dynamics might realistically manifest in interpersonal interactions.
3. Story construction: write a fictional narrative driven primarily by the two characters' interaction, allowing for conflict, cooperation, or a mixture of both — always meaningful and character-driven. The plot must feel grounded, believable, and true to their psychological makeup, rather than contrived.

## Output

Clearly separated into three labeled sections, in this order:

```
Profile A
{comprehensive psychological profile of person A}

Profile B
{comprehensive psychological profile of person B}

Story
{fictional narrative in which the two characters are the central figures}
```

## Input

Information about two individuals, delimited by triple backticks:

```
Person A: Highly ambitious, detail-oriented, often perfectionistic. Has a fear of failure and tends to overwork. Childhood marked by pressure to achieve. Secretly desires freedom from expectations.
Person B: Warm, empathetic, values relationships over achievement. Struggles with self-assertion, avoids conflict. Childhood marked by neglect. Desires to be seen and valued. Often represses anger.
```

Adapted from the Fabric pattern `create_story_about_people_interaction`.
