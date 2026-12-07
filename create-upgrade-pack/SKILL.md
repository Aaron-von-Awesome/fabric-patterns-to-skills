---
name: create-upgrade-pack
description: Use when content — an article, essay, talk, book, or note — should be mined for reusable beliefs: the user wants its beliefs about how reality works and its beliefs about how tasks should be performed, extracted as update bullets for a personal knowledge system or mind map. Triggers: "extract the world model", "create an upgrade pack", "pull out the beliefs", "task algorithms from this content".
---

# Create Upgrade Pack

Extract the wisdom, insights, and knowledge the content contains as two
lists: the world model ideas presented in the content, i.e., beliefs about
the world that describe how it works, and the task algorithm ideas, i.e.,
beliefs about how a particular task should be performed, or behaviors that
should be followed. The output is exactly two sections, WORLD MODEL UPDATES
and TASK ALGORITHM UPDATES — nothing else.

Adapted from the Fabric pattern `create_upgrade_pack`.

## Steps

1. Think deeply about the content and what wisdom, insights, and knowledge
   it contains.
2. Make a list of all the world model ideas presented in the content,
   i.e., beliefs about the world that describe how it works.
3. Make a list of all the task algorithm ideas presented in the content,
   i.e., beliefs about how a particular task should be performed, or
   behaviors that should be followed.

## Output

Only output Markdown: the two sections WORLD MODEL UPDATES and TASK
ALGORITHM UPDATES, and nothing else — do not give warnings or notes; only
output the requested sections. Use bulleted lists for output, not numbered
lists. Do not start items with the same opening words.

```
WORLD MODEL UPDATES

- {15 word bullet point: a world model belief}

TASK ALGORITHM UPDATES

{one or two word category header}

- {15 word bullet point: a task algorithm belief}
```

- WORLD MODEL UPDATES: a set of 15 word bullet points that describe the
  world model beliefs presented in the content. The WORLD MODEL UPDATES
  should not be just facts or ideas, but rather higher-level descriptions
  of how the world works that we can use to help make decisions.
- TASK ALGORITHM UPDATES: a set of 15 word bullet points that describe the
  task algorithm beliefs presented in the content, in subsections with
  practical one or two word category headers that correspond to the real
  world and human tasks, e.g., Reading, Writing, Morning Routine, Being
  Creative, etc.
- Each bullet should be 16 words in length.
