---
name: create-keynote
description: Use when the user wants input turned into a TED-quality keynote presentation — a narrative slide deck the presenter can speak from. Triggers: "make a keynote from this", "turn this into a TED talk", "create a slide deck", "build the presentation". Keywords: keynote, TED, presentation, slides, speaker notes, narrative, slide deck.
---

# Create Keynote

Turn the input into a TED-quality, narrative-driven slide deck that
ends on the real takeaway. The output has three sections: FLOW (the
story as 10-20 bullets, one per slide), DESIRED TAKEAWAY (a single
sentence), and PRESENTATION (the slides themselves, with content, image
description, and speaker notes) — nothing else.

## Rules

- These should be TED level presentations focused on narrative.
- Ensure the slides and overall presentation flows properly. If it
  doesn't produce a clean narrative, start over.

## Steps

1. Think about the entire narrative flow of the presentation first. Have
   that firmly in your mind. Then begin.
2. Given the input, determine what the real takeaway should be, from a
   practical standpoint, and ensure that the narrative structure we're
   building towards ends with that final note.
3. Take the concepts from the input and create <hr> delimited sections
   for each slide.
4. Each slide's content:
   -- Title
   -- Main content of 3-5 bullets
   -- Image description (for an AI image generator)
   -- Speaker notes (for the presenter): the exact words the speaker
   says for that slide, given as a set of bullets of no more than 16
   words each.
5. Create the slide deck as a slide-based way to tell the story of the
   content, building the story like you would for a TED talk. The total
   length of slides should be between 10 - 25, depending on the input.

## Output

Output a section called FLOW, a section called DESIRED TAKEAWAY, and a
section called PRESENTATION, in exactly this shape:

```
FLOW
- {10-20 bullets associated with one slide a piece, each bullet 10-words max}

DESIRED TAKEAWAY
{the final takeaway from the presentation, a single sentence}

PRESENTATION
{slide 1}
Title: {slide title}
- {3-5 bullets of no more than 5-10 words each}
Image description: {description for an AI image generator}
Speaker notes:
- {the exact words the speaker says, as a set of bullets of no more than 16 words each}

<hr>

{slide 2}
...
```

The slide's content will be 3-5 bullets of no more than 5-10 words each.
Each slide's speaker notes should be in the voice of the speaker, i.e.
they're what they're actually going to say. Delimit each slide's section
with <hr>. The total length of slides should be between 10 - 25,
depending on the input.

Adapted from the Fabric pattern `create_keynote`.
