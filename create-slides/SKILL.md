---
name: create-slides
description: Use when a document or content needs to become a presentation — the user wants a slideshow to help a presenter convey key points or a narrative to a general audience. Triggers: "make slides from this", "turn this document into a presentation", "create a slide deck for this".
---

# Create Slides

Turn a document into a slideshow that assists a presenter in conveying
its key points: a narrative structure and an engaging sequence of theses
for a general audience, illustrated visually. The output is a single,
autonomous HTML document modeling the slideshow in the Reveal.js
framework, with inline SVG illustrations (Three.js for 3D, Vis.js for
network visualizations) — nothing outside the `<html></html>` tags.

## Rules

- A slide show is a means of providing relevant visual context to the audience to accompany the words of the presenter: avoid slides that are simple textual recitals, and limit textual content to the bare minimum necessary to illustrate the idea.
- Strive for appropriate visual illustrations relevant to what is being said (charts, diagrams, maps, icons, pointers, etc).
- Prefer a light, minimalistic theme.
- Include animation and/or interactivity only where they would benefit exposition; generally do not overdo it.

## Steps

1. Analyze the full contents and understand the information they intend to convey in full depth.
2. Come up with a narrative structure to convey this narrative in the most efficient way to a general audience.
3. Craft an engaging sequence of theses that best represent this narrative.
4. Design the slideshow to assist the presenter in communicating these theses in the best possible way.

## Output

A single, autonomous HTML document using the Reveal.js framework to model
the slideshow, making ample use of inline SVG to provide illustrations.
If a 3D illustration would be appropriate, use the Three.js framework.
For network visualizations prefer Vis.js. Do not output anything outside
the `<html></html>` tags.

Adapted from the Fabric pattern `create_slides`.
