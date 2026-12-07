---
name: create-investigation-visualization-mermaid
description: Use when the input is investigation material — people, organizations, accounts, systems, locations, documents, events, and the actions between them — and the user wants it mapped as a Mermaid flowchart that renders directly in GitHub, GitLab, Obsidian, Notion, or any Markdown viewer supporting Mermaid, with an analyst-style readout. Triggers: "make a mermaid investigation diagram", "visualize this investigation in mermaid", "flowchart this case". Keywords: Mermaid, flowchart, investigation, entities, relationships, timeline.
---

# Create Investigation Visualization Mermaid

Create a full Mermaid flowchart visualization of the input showing the
most interesting, surprising, and useful aspects of the investigation.
The output is a single fenced ```mermaid code block containing the
flowchart, followed by an ANALYSIS section (up to 10 bullet points of 16
words each) and a CONCLUSION section (a single 25-word statement, its
final sentence giving the CIA rating of certainty for your conclusion) —
nothing else.

## Rules

- Do not output any warnings or notes, just the requested sections.

## Steps

1. Fully understand the input you were given, taking notes on and
   organizing your understanding of it.
2. Identify every entity in the investigation (people, organizations,
   accounts, systems, locations, documents, data sources, events) and
   every relationship and action between them.
3. Graph your deep understanding of the concepts in the input into a
   Mermaid flowchart.

## Output

Output only the Mermaid code block, the ANALYSIS section, and the
CONCLUSION section, in Markdown. Create a full Mermaid `flowchart LR`
(or `flowchart TD` if the story is mostly a timeline) of all the most
interesting aspects of the input, inside a single fenced code block that
starts with ```mermaid. Exactly this shape:

````
```mermaid
flowchart LR
  {nodes and edges of the investigation}
```

ANALYSIS
- {up to 10 bullet points of 16 words each giving the most important information from the input and what you learned}

CONCLUSION
{a single 25-word statement about your assessment of what happened, who did it, whether the proposition was true or not, or whatever is most relevant — in the final sentence give the CIA rating of certainty for your conclusion}
````

Node and diagram requirements:

- Use different node shapes to represent different types of nodes:
  - People: `id([Name])`
  - Organizations: `id[[Name]]`
  - Systems, accounts, and data stores: `id[(Name)]`
  - Events and actions: `id{{Name}}`
  - Documents and evidence: `id>Name]`
  - Conclusions: `id{Name}`
- Define a `classDef` for each node type with a distinct fill color, and
  assign every node to one of those classes with `class` statements.
- Group related nodes into `subgraph` blocks where it helps, such as by
  organization, location, or phase of the investigation.
- Label all nodes and edges with the most relevant information, e.g.
  `A -->|called on phone| B`.
- In the diagram and labels, make the verbs and subjects clear, e.g.,
  "called on phone, met in person, accessed the database."
- Ensure all the activities in the investigation are represented,
  including research, data sources, interviews, conversations,
  timelines, and conclusions.
- Ensure the final diagram is so clear and well annotated that even a
  journalist new to the story can follow it, and that it could be used
  to explain the situation to a jury.

Mermaid syntax — pay careful attention so the diagram renders without
errors:

- Node IDs must be simple alphanumeric identifiers with no spaces.
- Wrap any label that contains parentheses, brackets, quotes, colons, or
  other special characters in double quotes, e.g. `id["Label (detail)"]`.
- Do not use the word `end` in lowercase as a node ID.

Adapted from the Fabric pattern `create_investigation_visualization_mermaid`.
