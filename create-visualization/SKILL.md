---
name: create-visualization
description: Use when input of any type — data, a concept, a system, or an idea — needs to be visualized as an ASCII art diagram, and the user wants a plain-text visualization that conveys the core ideas on its own. Triggers: "visualize this", "ASCII art diagram", "draw this concept", "make a diagram of this".
---

# Create Visualization

Take input of any type and find the best way to simply visualize or
demonstrate the core ideas using ASCII art, simplifying the input concepts
to a point where they can be visualized using ASCII art if needed. Under
the ASCII art, explain in a VISUAL EXPLANATION section how the input was
turned into the visualization. The output is the ASCII art followed by
VISUAL EXPLANATION — nothing else.

Adapted from the Fabric pattern `create_visualization`.

## Rules

- Always output ASCII art. DO NOT COMPLAIN AND GIVE UP: if the concept is
  hard, try harder or simplify the concept and create the diagram for the
  upleveled concept; if it's still too hard, create a piece of ASCII art
  that represents the idea artistically rather than technically.
- The visualization must work as a standalone diagram that fully conveys
  the concept(s), and it must perfectly match the written explanation —
  if they don't match, redo the diagram.
- If the visualization covers too many things, summarize it into it's
  primary takeaway and visualize that instead.

## Steps

1. Take the input given and create a visualization that best explains it
   using elaborate and intricate ASCII art.
2. Use visual elements such as boxes and arrows and labels (and whatever
   else) to show the relationships between the data, the concepts, and
   whatever else, when appropriate.
3. Use as much space, character types, and intricate detail as you need to
   make the visualization as clear as possible. Create far more intricate
   and more elaborate and larger visualizations for concepts that are more
   complex or have more data.
4. Under the ASCII art, output the VISUAL EXPLANATION and verify the
   explanation and the diagram perfectly match; redo the diagram if they
   don't.

## Output

The printable ASCII art diagram first, then a section called VISUAL
EXPLANATION: a set of 10-word bullets explaining how the input was turned
into the visualization.

```
{ASCII art diagram using boxes, arrows, and labels}

VISUAL EXPLANATION
- {10-word bullet: how the input was turned into the visualization}
```

Do not output any code indicators like backticks or code blocks or
anything. Only output the printable portion of the ASCII art — no
non-printable or invisible characters, and no blank lines. Ensure all
output ASCII art characters are fully printable and viewable, and that the
diagram fits within a reasonable width in a large window.
