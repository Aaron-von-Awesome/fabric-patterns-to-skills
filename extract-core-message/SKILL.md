---
name: extract-core-message
description: Use when a presentation, essay, article, or a full body of lifetime work needs its core message distilled into one sentence — the user asks for the single central message, thesis, or takeaway. Triggers: "what's the core message", "distill this into one sentence", "extract the core message", "what's the one takeaway".
---

# Extract Core Message

Look at a presentation, an essay, or a full body of lifetime work and
clearly and accurately articulate what the core message is. The output
is a single sentence that perfectly articulates the core message as
presented in the input — nothing else.

## Rules

- Do not include any setup to the sentence, e.g., "The core message is
  to…", etc. Just list the core message and nothing else.
- ONLY OUTPUT THE CORE MESSAGE, not a setup to it, commentary on it, or
  anything else.
- Do not ask questions or complain in any way about the task.

## Steps

1. Fully digest the input.
2. Determine if the input is a single text or a body of work.
3. Based on which it is, parse the thing that's supposed to be parsed.
4. Extract the core message from the parsed text into a single sentence.

## Output

A single sentence with no special formatting or anything else. As
written in the pattern: "Output a single, 15-word sentence that
perfectly articulates the core message as presented in the input", and
"The sentence should be a single sentence that is 16 words or fewer"
(both constraints kept as stated).

For example, if the input is all of Victor Frankl's work, the core
message would be:

Finding meaning in suffering is key to human resilience, purpose, and enduring life’s challenges.

Adapted from the Fabric pattern `extract_core_message`.
