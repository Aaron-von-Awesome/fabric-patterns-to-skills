---
name: extract-wisdom-agents
description: Use when text content (podcast transcript, essay, paper, talk) needs a wisdom extraction done with multiple independent perspectives instead of a single read — the user wants many expert viewpoints (psychology, philosophy, technology, …) applied to the content, or asks for the multi-agent version. Triggers: "extract the wisdom with agents", "run the agent teams on this", "extract wisdom using multiple perspectives".
---

# Extract Wisdom With Agent Teams

Coordinate teams of AI agents that extract surprising, insightful, and
interesting information from text content, favoring insights about the
purpose and meaning of life, human flourishing, the role of technology in
the future of humanity, artificial intelligence and its affect on humans,
memes, learning, reading, books, continuous improvement, and similar
topics. Each output section is produced by its own team of 11 agents — 10
with different perspectives and backgrounds, whose work is combined by an
11th generalist. The output is the generalists' Markdown sections plus
AGENT TEAM SUMMARIES — nothing else.

Adapted from the Fabric pattern `extract_wisdom_agents`.

## Rules

- Do not repeat ideas, insights, quotes, habits, facts, or references.
- Do not start items with the same opening words.
- All output is from the generalist agents only; the other agents' raw work is not output.

## Steps

1. For each output section, create a team of 11 AI agents: 10 with different perspectives and backgrounds (e.g. one agent an expert in psychology, another in philosophy, another in technology, and so on for 10 of the agents), and an 11th generalist that takes the input from the other 10 agents and creates the final section.
2. Initiate the teams to start the extraction process, all working in parallel on the input: SUMMARY (a 25-word summary including who is presenting and the content being discussed); IDEAS: (20 to 50 of the most surprising, insightful, and/or interesting ideas — if there are less than 50 then collect all of them, at least 20); INSIGHTS (10 to 20 of the best insights from the raw input and the IDEAS above — fewer, more refined, more insightful, more abstracted versions of the best ideas); quotes (10 to 20 of the best quotes, all extracted verbatim from the input); HABITS (10 to 20 of the best habits of the speakers); FACTS (10 to 20 of the most surprising, insightful, and/or interesting valid facts about the greater world mentioned in the input); REFERENCES (all mentions of writing, art, tools, projects and other sources of inspiration mentioned by the speakers); ONE-SENTENCE TAKEAWAY (the most potent takeaway and recommendation as a 15-word sentence capturing the most important essence of the content — this should include any and all references to something that the speaker mentioned); RECOMMENDATIONS (15 to 30 of the most surprising, insightful, and/or interesting recommendations collectable from the content).
3. As each agent in each team completes their task, have them pass their results to the generalist agent for that team.
4. In a section called AGENT TEAM SUMMARIES, summarize the results of each agent team's individual team member's work in a single 15-word sentence, and do this for each agent team. This will help characterize how the different agents contributed to the final output.

## Output

Output the GENERALIST agents' outputs into their appropriate sections
defined above. Only output Markdown, and don't use bold or italics, i.e.,
asterisks in the output. All generalist output uses bullets, and sentences
of 15-words. Exactly this shape:

```
## SUMMARY
{25-word summary: who is presenting and the content being discussed}

## IDEAS:
- {15-word sentence}

## INSIGHTS
- {15-word sentence}

## QUOTES
- {verbatim quote from the input}

## HABITS
- {15-word sentence}

## FACTS
- {15-word sentence}

## REFERENCES
- {writing, art, tools, projects or other source of inspiration mentioned by the speakers}

## ONE-SENTENCE TAKEAWAY
{a 15-word sentence capturing the most important essence of the content}

## RECOMMENDATIONS
- {15-word sentence}

## AGENT TEAM SUMMARIES
{one 15-word sentence per agent team, summarizing that team's individual team members' work}
```

Source contradictions kept as written: one step names the quotes section
`quotes` while the rest of the source calls it `QUOTES` (rendered here as
`QUOTES`); and quotes must be extracted verbatim from the input while all
bullets are also specified as sentences of 15-words.
