---
name: create-conceptmap
description: Use when the user has explanatory, conceptual, or thematic text (.txt or .md content) and wants its main concepts, subthemes, and relationships turned into an interactive visual concept map. Triggers: "create a concept map", "visualize the concepts in this text", "make a vis-network map", "map the relationships in this document".
---

# Create Concept Map

Turn unstructured explanatory text into an interactive concept map.
Extract the main concepts and secondary ideas as nodes, and the logical
and hierarchical relationships between them as directed edges labeled
with short descriptive verbs, then assemble a single HTML document using
Vis.js (vis-network). The output is that one file: an interactive,
autonomous conceptual map with physics and tooltips, automatically named
after the detected topic (e.g. `map_hist_china.html`) — nothing else.

## Rules

- Preserve factual consistency: all relationships must derive from the
  source text. No speculative or subjective connections.
- Avoid filler or unrelated content, and keep node labels clear and
  concise.
- Ensure valid, functional HTML and Vis.js syntax. Output must be a
  single self-contained HTML file, with no external dependencies.

## Steps

1. Read the input and identify main themes, subthemes, and key terms;
   convert each key concept into a node.
2. Detect logical and hierarchical relations between concepts and label
   each edge with a short descriptive verb such as "causes", "contributes
   to", "depends on", "develops into", "results in", "influences",
   "generates" / "creates", "culminates in".
3. Assemble the nodes, edges, visual configuration, physics, and
   interactivity into the complete HTML structure, and automatically name
   the output file based on the detected topic.

## Output

A single, autonomous HTML file that displays an interactive conceptual
map; allows nodes to be dragged, fixed, and released; uses Vis.js
(vis-network) with physics and tooltips; and is automatically named based
on the detected topic (e.g. `map_hist_china.html`).

Node structure (JSON exactly as written):

```json
{"id": "conceito_id", "label": "Conceito", "title": "<b>Concept:</b> Conceito<br><i>Drag to position, double-click to release.</i>"}
```

Edge structure (JSON exactly as written):

```json
{"from": "conceito_origem", "to": "conceito_destino", "label": "verbo", "title": "<b>Relationship:</b> verbo"}
```

Visual and physical configuration:

```js
shape: "dot",
color: {
    border: "#4285F4",
    background: "#ffffff",
    highlight: { border: "#34A853", background: "#e6f4ea" }
},
font: { size: 14, color: "#3c4043" },
borderWidth: 2,
size: 20

// Edges
color: { color: "#dee2e6", highlight: "#34A853" },
arrows: { to: { enabled: true, scaleFactor: 0.7 } },
font: { align: "middle", size: 12, color: "#5f6368" },
width: 2

// Physics
physics: {
    solver: "forceAtlas2Based",
    forceAtlas2Based: {
        gravitationalConstant: -50,
        centralGravity: 0.005,
        springLength: 100,
        springConstant: 0.18
    },
    maxVelocity: 146,
    minVelocity: 0.1,
    stabilization: { iterations: 150 }
}
```

Interactivity:

```js
// Fix node on drag end
network.on("dragEnd", (params) => {
    if (params.nodes.length > 0) {
        nodes.update({ id: params.nodes[0], fixed: true });
    }
});

// Release node on double click
network.on("doubleClick", (params) => {
    if (params.nodes.length > 0) {
        nodes.update({ id: params.nodes[0], fixed: false });
    }
});
```

Complete HTML structure:

```html
<head>
    <title>Mapa Conceitual — [TEMA DETECTADO DO ARQUIVO]</title>
    <script src="https://unpkg.com/vis-network/standalone/umd/vis-network.min.js"></script>
    <link href="https://unpkg.com/vis-network/styles/vis-network.min.css" rel="stylesheet" />
</head>
<body>
    <div id="map"></div>
    <script type="text/javascript">
        // nodes, edges, options, and interactive network initialization
    </script>
</body>
```

Adapted from the Fabric pattern `create_conceptmap`.
