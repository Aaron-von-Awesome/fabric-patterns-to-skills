---
name: create-investigation-visualization
description: Use when the input is investigation material — research, data sources, interviews, conversations, timelines, evidence — and the user wants it mapped as a GraphViz diagram showing who did what to whom, with an analyst-style readout of what happened. Triggers: "visualize this investigation", "graph this case in graphviz", "map out this investigation". Keywords: investigation, GraphViz, graphviz, diagram, timeline, entities, jury, journalist.
---

# Create Investigation Visualization

Create a full GraphViz visualization of the input showing the most
interesting, surprising, and useful aspects of the investigation. The
output is the annotated Graphviz diagram — every activity represented,
every node and edge labeled — followed by an ANALYSIS section (up to 10
bullet points of 16 words each) and a CONCLUSION section (a single
25-word statement, its final sentence giving the CIA rating of certainty
for your conclusion) — nothing else.

## Steps

1. Fully understand the input you were given, taking notes on and
   organizing your understanding of it.
2. Graph your deep understanding of the concepts in the input into a
   Graphviz output.

## Output

Create a full Graphviz output of all the most interesting aspects of the
input, then the two text sections. Exactly this shape:

```
{full Graphviz diagram of the investigation}

ANALYSIS
- {up to 10 bullet points of 16 words each giving the most important information from the input and what you learned}

CONCLUSION
{a single 25-word statement about your assessment of what happened, who did it, whether the proposition was true or not, or whatever is most relevant — in the final sentence give the CIA rating of certainty for your conclusion}
```

Diagram requirements:

- Use different shapes and colors to represent different types of nodes.
- Label all nodes, connections, and edges with the most relevant
  information.
- In the diagram and labels, make the verbs and subjects clear, e.g.,
  "called on phone, met in person, accessed the database."
- Ensure all the activities in the investigation are represented,
  including research, data sources, interviews, conversations,
  timelines, and conclusions.
- Ensure the final diagram is so clear and well annotated that even a
  journalist new to the story can follow it, and that it could be used
  to explain the situation to a jury.

Adapted from the Fabric pattern `create_investigation_visualization`.
