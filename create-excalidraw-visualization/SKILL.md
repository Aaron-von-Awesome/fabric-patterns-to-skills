---
name: create-excalidraw-visualization
description: Use when the user wants the relationships between complex ideas and concepts in the input (projects, strategies, challenges, goals, etc.) visualized as an Excalidraw diagram. Triggers: "create an excalidraw visualization", "make an excalidraw diagram of this", "visualize these relationships in excalidraw", "map this to excalidraw schema".
---

# Create Excalidraw Visualization

Map the concepts in the input and the relationships between them into
Excalidraw diagram syntax so humans can visualize how they connect. The
output is pure Excalidraw schema JSON for a single file that can be
imported directly into Excalidraw — no preamble, no follow-on text — with
all the arrows and appropriate relationship components that preserve the
meaning of the original input — nothing else.

## Rules

- Output pure Excalidraw schema JSON only: no preamble or follow-on text
  that breaks the format.
- Include all the arrows and appropriate relationship components that
  preserve the meaning of the original input.
- Ensure all components are high contrast on a white background.

## Steps

1. Deeply study the input and map how every item relates to all the
   others — e.g. how a project relates to a strategy, and which
   strategies are addressing which challenges, and which challenges are
   obstructing which goals.
2. Analyze and improve this mapping.

## Output

Pure Excalidraw schema JSON, output without code fences or any other
formatting (Excalidraw adds the fencing when importing). Top-level
attributes: `type` ("excalidraw"), `version` (number), `source`
("https://excalidraw.com"), `elements` (an array of objects representing
excalidraw elements on canvas), `appState` (application
state/configuration), `files` (data for image elements). Exactly this
shape (JSON exactly as written):

```json
{
  // schema information
  "type": "excalidraw",
  "version": 2,
  "source": "https://excalidraw.com",

  // elements on canvas
  "elements": [
    // example element
    {
      "id": "pologsyG-tAraPgiN9xP9b",
      "type": "rectangle",
      "x": 928,
      "y": 319,
      "width": 134,
      "height": 90
      /* ...other element properties */
    }
    /* other elements */
  ],

  // editor state (canvas config, preferences, ...)
  "appState": {
    "gridSize": 20,
    "viewBackgroundColor": "#ffffff"
  },

  // files data for "image" elements, using format `{ [fileId]: fileData }`
  "files": {
    // example of an image data object
    "3cebd7720911620a3938ce77243696149da03861": {
      "mimeType": "image/png",
      "id": "3cebd7720911620a3938c.77243626149da03861",
      "dataURL": "data:image/png;base64,iVBORWOKGgoAAAANSUhEUgA=",
      "created": 1690295874454,
      "lastRetrieved": 1690295874454
    }
    /* ...other image data objects */
  }
}
```

Adapted from the Fabric pattern `create_excalidraw_visualization`.
