---
name: create-markmap-visualization
description: Use when the user wants input of any type visualized as a Markmap mind map — its core ideas laid out in Markmap syntax that renders as an interactive mind map. Triggers: "make a markmap", "visualize this as a mind map", "turn this into markmap syntax", "markmap of this concept". Keywords: markmap, mind map, visualization, markdown, concept map.
---

# Create Markmap Visualization

Turn the input into a Markmap visualization that best explains its core
ideas. The output is Markmap syntax — a `markmap:` options block, a `---`
separator, then markdown headings and lists — followed by a section
called VISUAL EXPLANATION with 10-word bullets explaining how the input
was turned into the visualization — nothing else.

## Rules

- Always output Markmap syntax, even if you have to simplify the input
  concepts to a point where it can be visualized using Markmap.
- DO NOT COMPLAIN AND GIVE UP. If it's hard, just try harder or simplify
  the concept and create the diagram for the upleveled concept. Create a
  diagram no matter what.
- If the visualization covers too many things, summarize it into its
  primary takeaway and visualize that instead.
- The explanation and the diagram must perfectly match, and if they
  don't redo the diagram.
- Do not output any code indicators like backticks or code blocks or
  anything.

## Steps

1. Take the input given and create a visualization that best explains it
   using proper MarkMap syntax.
2. Ensure that the visual would work as a standalone diagram that would
   fully convey the concept(s).
3. Use visual elements such as boxes and arrows and labels (and whatever
   else) to show the relationships between the data, the concepts, and
   whatever else, when appropriate.
4. Use as much space, character types, and intricate detail as you need
   to make the visualization as clear as possible. Create far more
   intricate and more elaborate and larger visualizations for concepts
   that are more complex or have more data.

## Output

Output the Markmap syntax with no backticks or code blocks around it,
then the VISUAL EXPLANATION section. Markmap supports formatted lists
(strong, del, italic, highlight, inline code, checkboxes), Katex, code
blocks, tables, and images. Note that if blocks and lists appear at the
same level, the lists will be ignored. Exactly this shape:

````
markmap:
  colorFreezeLevel: 2
---

# {central concept}

## {branch}
{nested lists, links, and content showing the relationships}

{further branch headings and their nested content}

VISUAL EXPLANATION
- {10-word bullet explaining how the input was turned into the visualization}
- {10-word bullet}
{...}
````

Under the diagram, output a section called VISUAL EXPLANATION that
explains in a set of 10-word bullets how the input was turned into the
visualization. Ensure that the explanation and the diagram perfectly
match, and if they don't redo the diagram.

Adapted from the Fabric pattern `create_markmap_visualization`.
