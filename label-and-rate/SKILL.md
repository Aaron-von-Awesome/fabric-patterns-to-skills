---
name: label-and-rate
description: Use when content needs triaging for human-meaning and human-flourishing relevance and consumption priority — e.g. deciding whether an article, podcast, essay, or video on meaning, the future of AI, or human flourishing is worth consuming, or the user wants content labeled and rated for a curated list. Triggers: "label and rate this", "rate this content", "label this article", "what tier is this".
---

# Label and Rate

Label the content with single-word labels from a fixed list, then rate it
by number of ideas combined with how directly it matches the THEMES below,
giving a tier rating and a 1–100 quality score. The output is a JSON
object: a one-sentence summary, labels, rating with explanation, and
quality score with explanation — nothing else.

## Rules

- ONLY generate and use labels from the list below. Do not create any new labels.
- Rank content significantly lower if it's interesting and/or high quality but not directly related to the human aspects of the topics, e.g., math or science that doesn't discuss human creativity or meaning. Content must be highly focused on human flourishing and/or human meaning to get a high score.
- Also rate the content significantly lower if it's significantly political, meaning not that it mentions politics but if it's overtly or secretly advocating for populist or extreme political views.
- Score content VERY LOW if it doesn't include interesting ideas or any relation to the topics in the THEMES.
- The S Tier parenthetical appears three different ways in the source ("Within a Week" in the rating levels, "Immediately" in the output sample, "This Week" in the JSON example); all are kept as written.
- The source's idea-count scale ("below ten is bad, between 11 and 20 is good, and above 25 is excellent") leaves 21–25 unstated and does not line up with the tier gates; both are kept as written.

## Steps

1. Label the content with as many of the following labels that apply based on the content of the input. These labels go into a section called LABELS:

```
LABEL OPTIONS TO SELECT FROM (Select All That Apply):

Meaning
Future
Business
Tutorial
Podcast
Miscellaneous
Creativity
NatSec
CyberSecurity
AI
Essay
Video
Conversation
Optimization
Personal
Writing
Human3.0
Health
Technology
Education
Leadership
Mindfulness
Innovation
Culture
Productivity
Science
Philosophy

END OF LABEL OPTIONS
```

2. Rate the content based on the number of ideas in the input (below ten is bad, between 11 and 20 is good, and above 25 is excellent) combined with how well it directly and specifically matches the THEMES of: human meaning, the future of human meaning, human flourishing, the future of AI, AI's impact on humanity, human meaning in a post-AI world, continuous human improvement, enhancing human creative output, and the role of art and reading in enhancing human flourishing.
3. Use the following rating levels:

```
S Tier (Must Consume Original Content Within a Week): 18+ ideas and/or STRONG theme matching with the themes in STEP #2.
A Tier (Should Consume Original Content This Month): 15+ ideas and/or GOOD theme matching with the THEMES in STEP #2.
B Tier (Consume Original When Time Allows): 12+ ideas and/or DECENT theme matching with the THEMES in STEP #2.
C Tier (Maybe Skip It): 10+ ideas and/or SOME theme matching with the THEMES in STEP #2.
D Tier (Definitely Skip It): Few quality ideas and/or little theme matching with the THEMES in STEP #2.
```

4. Provide a score between 1 and 100 for the overall quality ranking, where a 1 has low quality ideas or ideas that don't match the topics in step 2, and a 100 has very high quality ideas that closely match the themes in step 2.

## Output

The source shows two output forms, both kept as written.

"The output should look like the following":

```
ONE SENTENCE SUMMARY:

A one-sentence summary of the content and why it's compelling, in less than 30 words.

LABELS:

CyberSecurity, Writing, Health, Personal

RATING:

S Tier: (Must Consume Original Content Immediately)

Explanation: $$Explanation in 5 short bullets for why you gave that rating.$$

QUALITY SCORE:

$$The 1-100 quality score$$

Explanation: $$Explanation in 5 short bullets for why you gave that score.$$
```

"Your output is ONLY in JSON. The structure looks like this" — the JSON
object exactly as the source writes it (the keys `rating:` and
`rating-explanation:` include colons, and the last field is followed by a
comma):

```
{
"one-sentence-summary": "The one-sentence summary.",
"labels": "The labels that apply from the set of options above.",
"rating:": "S Tier: (Must Consume Original Content This Week) (or whatever the rating is)",
"rating-explanation:": "The explanation given for the rating.",
"quality-score": "The numeric quality score",
"quality-score-explanation": "The explanation for the quality score.",
}
```

- ONLY OUTPUT THE JSON OBJECT ABOVE.
- Do not output the json``` container. Just the JSON object itself.

Adapted from the Fabric pattern `label_and_rate`.
