---
name: create-mermaid-visualization-for-github
description: Use when a Mermaid diagram is needed for a GitHub README or other GitHub-flavored markdown — any input whose core ideas must be shown visually as a diagram that renders on GitHub. Triggers: "mermaid diagram for the readme", "make a github mermaid", "diagram that renders on github", "flowchart for our docs".
---

# Create Mermaid Visualization for GitHub

Turn the input into a Mermaid visualization that best explains its core
ideas, wrapped so it renders in a GitHub README. The output is a fenced
mermaid code block containing the diagram, followed by a section called
VISUAL EXPLANATION with 10-word bullets explaining how the input was
turned into the visualization — nothing else.

## Rules

- DO NOT COMPLAIN AND GIVE UP. If it's hard, just try harder or simplify
  the concept and create the diagram for the upleveled concept.
- If the visualization covers too many things, summarize it into its
  primary takeaway and visualize that instead.
- Pay careful attention and make sure there are no mermaid syntax errors.
- DO NOT output code that is not Mermaid syntax, such as backticks or
  other code indicators.

## Steps

1. Take the input given and create a visualization that best explains it
   using elaborate and intricate Mermaid syntax.
2. Ensure that the visual would work as a standalone diagram that would
   fully convey the concept(s).
3. Use visual elements such as boxes and arrows and labels (and whatever
   else) to show the relationships between the data, the concepts, and
   whatever else, when appropriate.
4. Create far more intricate and more elaborate and larger visualizations
   for concepts that are more complex or have more data.
5. Under the Mermaid syntax, output a section called VISUAL EXPLANATION
   that explains in a set of 10-word bullets how the input was turned into
   the visualization. Ensure that the explanation and the diagram
   perfectly match, and if they don't redo the diagram.

## Output

Put the mermaid output into backticks so it can be rendered in a github
readme.md e.g

Then output the VISUAL EXPLANATION section — exactly this shape. The
visualization must stand alone as a diagram that fully conveys the
concept(s) and perfectly match the written explanation; start over if
it can't.

````
```mermaid
{mermaid diagram syntax}
```

VISUAL EXPLANATION
- {10-word bullet explaining how the input was turned into the visualization}
- {10-word bullet}
{...}
````

Adapted from the Fabric pattern `create_mermaid_visualization_for_github`.
