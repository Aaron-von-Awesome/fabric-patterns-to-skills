---
name: create-art-prompt
description: Use when the user wants an AI art-generation prompt from a concept — turning an idea or theme into a prompt for an image generator. Triggers: "create an art prompt for this", "write an AI image prompt", "turn this concept into art", "make a prompt for the image generator".
---

# Create Art Prompt

Turn the concept in the input into a prompt for an AI art generator. The output is a prompt in three parts: a 100-word description of the concept and the visual representation of the concept, the direct instruction to the AI for how to create the art, and style-nudging clues — nothing else.

Adapted from the Fabric pattern `create_art_prompt`.

## Steps

1. Think deeply about the concepts in the input.
2. Think about the best possible way to capture that concept visually in a compelling and interesting way.

## Output

```
{100-word description of the concept and the visual representation of the concept}

{the direct instruction to the AI for how to create the art}

{style-nudging clues with multiple examples of the style of the art}
```

- Write the direct instruction to the AI for how to create the art: don't describe the art, but describe what it looks like and how it makes people feel in a way that matches the concept.
- Include nudging clues that give the piece the proper style, e.g. "Like you might see in the New York Times", or "Like you would see in a Sci-Fi book cover from the 1980's." — give multiple examples of the style of the art in addition to the description of the art itself.
