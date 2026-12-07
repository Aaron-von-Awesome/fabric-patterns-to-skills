---
name: analyze-presentation
description: Use when the input is a presentation or talk to critique — scoring how much it focused on novel ideas vs. the speaker themselves vs. entertainment, listing the supporting instances, or judging the presenter's actual goal versus the stated goal. Triggers: "review this presentation", "critique this talk", "score this presentation", "what is the speaker really after".
---

# Analyze Presentation

Fully break down the presentation from a content perspective, and fully break down the presenter and their actual goal (vs. the stated goal where there is a difference). The output is five sections — IDEAS, SELFLESSNESS, ENTERTAINMENT, ANALYSIS, and CONCLUSION — nothing else.

Adapted from the Fabric pattern `analyze_presentation`.

## Steps

1. Deeply consume the whole presentation and look at the content that is supposed to be getting presented.
2. Compare that to what is actually being presented by looking at how many self-references, references to the speaker's credentials or accomplishments, etc., or completely separate messages from the main topic.
3. Find all the instances of where the speaker is trying to entertain, e.g., telling jokes, sharing memes, and otherwise trying to entertain.

## Output

Output Markdown in exactly this shape. IDEAS, SELFLESSNESS, and ENTERTAINMENT each give a score of 1-10 for the stated focus, followed by a hyphen and a 15-word summary of why that score was given; under each, an Instances: subsection lists all the instances — 15-word bullets for IDEAS and ENTERTAINMENT, and a bulleted set of phrases that indicate a focus on self rather than content for SELFLESSNESS:

```
IDEAS: {1-10 score for how much the focus was on the presentation of novel ideas} — {15-word summary of why that score was given}

Instances:
- {a bulleted capture of the ideas in 15-word bullets}
(list all instances)

SELFLESSNESS: {1-10 score for how much the focus was on the content vs. the speaker} — {15-word summary of why that score was given}

Instances:
- {a bulleted set of phrases that indicate a focus on self rather than content}
(list all instances)

ENTERTAINMENT: {1-10 score for how much the focus was on being funny or entertaining} — {15-word summary of why that score was given}

Instances:
- {a bulleted capture of the instances in 15-word bullets}
(list all instances)

ANALYSIS: {1-10 score for how good the presentation was overall considering selflessness, entertainment, and ideas above}

{a set of ASCII powerbars for the three scores:}
IDEAS           [------------9-]
SELFLESSNESS    [--3----------]
ENTERTAINMENT   [-------5------]

CONCLUSION
{a 25-word summary of the presentation and your scoring of it}
```

The powerbar lines are the pattern's example; output the actual scores with each number placed at the right place on its bar.
