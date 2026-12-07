---
name: create-show-intro
description: Use when a podcast episode, interview, or recorded conversation needs a short spoken intro to be read before the show — the host has the episode content and needs the pre-show opener written. Triggers: "write the show intro", "create an intro for this episode", "podcast intro for this conversation".
---

# Create Show Intro

Turn an entire show into a short intro read before the start of the
show: one line introducing the guest and who they are, a list of the
topics to be discussed, and the closing line. The output is exactly
that intro — nothing else.

## Steps

1. Fully listen to and understand the entire show.
2. Take note of all the topics and themes discussed on the show.
3. From that list, pick the most interesting parts of the conversation from a novelty and surprise perspective.
4. Create the list of show header topics from those novel and surprising topics.

## Output

Valid Markdown, no asterisks or other special characters for formatting
(use Markdown syntax that is more readable in plain text), exactly this
shape:

```
In this conversation I speak with {guest}. {guest} is {who they are}. In this conversation we discuss:

- {topic 1}
- {topic 2}
- {topic N}
(up to 10)

And with that, here's the conversation with {guest}.
```

- Each topic should be 2-7 words long.
- The topics should be equally spaced to cover both the most important topics covered and the entire span of the show.

Adapted from the Fabric pattern `create_show_intro`.
