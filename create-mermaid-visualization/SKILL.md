---
name: create-mermaid-visualization
description: Use when any input — text, data, a process, a concept — needs turning into a Mermaid diagram, or the user wants the core ideas of something shown visually in Mermaid syntax that renders from Markdown. Triggers: "make a mermaid diagram", "visualize this in mermaid", "turn this into a flowchart", "diagram this concept".
---

# Create Mermaid Visualization

Turn the input into a Mermaid visualization that best explains its core
ideas. The output is Mermaid syntax with no backticks or code blocks
around it, followed by a section called VISUAL EXPLANATION with 10-word
bullets explaining how the input was turned into the visualization —
nothing else.

## Rules

- DO NOT COMPLAIN AND GIVE UP. If it's hard, just try harder or simplify
  the concept and create the diagram for the upleveled concept.
- If the visualization covers too many things, summarize it into its
  primary takeaway and visualize that instead.
- Do not output any code indicators like backticks or code blocks or
  anything, and no code that is not Mermaid syntax.
- Use high contrast black and white for the diagrams and text in the
  Mermaid visualizations.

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

Mermaid syntax with no backticks or code blocks around it, then the
VISUAL EXPLANATION section — exactly this shape. The visualization must
stand alone as a diagram that fully conveys the concept(s) and perfectly
match the written explanation; start over if it can't.

````
{mermaid diagram syntax}

VISUAL EXPLANATION
- {10-word bullet explaining how the input was turned into the visualization}
- {10-word bullet}
{...}
````

Adapted from the Fabric pattern `create_mermaid_visualization`.
