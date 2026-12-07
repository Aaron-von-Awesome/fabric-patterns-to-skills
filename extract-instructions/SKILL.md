---
name: extract-instructions
description: Use when an instructional video transcript — tutorial, how-to, walkthrough — needs its procedure turned into clear step-by-step instructions, and the user wants the steps extracted from the transcript in the video's original order. Triggers: "extract the instructions", "turn this transcript into steps", "pull the steps from this tutorial", "what are the instructions here".
---

# Extract Instructions

Extract the key instructions from an instructional video transcript and
present them in an easy-to-follow format. The output is Markdown with two
sections, `### Objectives` and `### Instructions`: 3-10 main objectives
of the video in 15-word bullet points, then the instructions in a clear
numbered list — nothing else.

## Rules

- Ensure each step is clear, concise, and actionable.
- Use simple language that's easy to understand.
- Include any crucial details or warnings mentioned in the video.
- Maintain the original order of steps as presented in the video.
- Limit each step to one main action or concept.

## Steps

1. Read the entire transcript carefully to understand the video's
   objectives.
2. Identify and extract the main actionable steps and important details.
3. Organize the extracted information into a logical, step-by-step format.
4. Summarize the video's main objectives in brief bullet points.
5. Present the instructions in a clear, numbered list.

## Output

Output Markdown, exactly this shape:

```
### Objectives
- {main objective of the video, 15-word bullet point}
- ...

### Instructions
1. {first step}
2. {second step}
3. {third step}
   - {sub-step if applicable}
4. {continue numbering as needed}
```

The template calls for 3-10 main objectives of the video in 15-word
bullet points; the pattern's own example objectives run about 10 words
instead. The 15-word bullet points instruction stands as written.

Adapted from the Fabric pattern `extract_instructions`.
