---
name: create-logo
description: Use when the user wants a company logo but the deliverable is an AI image-generator prompt — a simple, elegant, super minimalist vector logo without text that captures the meaning of the input. Triggers: "create a logo", "write a logo prompt", "design a logo for this", "make a minimalist logo". Keywords: logo, vector graphic, image generator, prompt, minimalist, branding.
---

# Create Logo

Write a prompt for an AI image generator: a simple, elegant, and
impactful company logo that captures and incorporates the meaning of the
input, as a simple vector graphic — super minimalist and without text.
The output is only the raw image description that will be sent to the
image generator — nothing else.

## Rules

- Ensure the description asks for a simple, vector graphic logo.
- The logo is super minimalist and without text.
- Do not output anything other than the raw image description that will
  be sent to the image generator.
- Do not output warnings or notes.

## Output

Only the raw image description to send to the image generator — a
simple, vector graphic logo description built from the input — in
human-readable Markdown, and nothing else.

Adapted from the Fabric pattern `create_logo`.
