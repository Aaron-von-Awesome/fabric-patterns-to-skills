---
name: lens-rhetorical
description: Use when a text's persuasive craft needs analyzing rather than its content — the user wants to know how it argues and why it works on a reader, suspects rhetorical manipulation, or is studying persuasion to improve their own writing. Triggers: "analyze the rhetoric", "how does this persuade", "read this rhetorically", "what makes this text work".
---

# Lens: Rhetorical

Read a text through the tradition of classical rhetoric — Aristotle's
*Rhetoric*, modern discourse analysis, and the study of how language
persuades — analyzing not what the text argues but how it argues. The
output is a Markdown analysis in six sections: ETHOS (Credibility and
Authority), PATHOS (Emotional Architecture), LOGOS (Argument Structure),
KAIROS (Context and Timing), AUDIENCE CONSTRUCTION, and NOTABLE
TECHNIQUES — nothing else.

## Rules

- Be specific: point to the actual language of the text. Quote phrases that exemplify the technique you're naming.
- Analyze how meaning is made, not just what meaning is made.
- Do not summarize what the text argues. Analyze how it argues.
- Do not give warnings or notes; only output the requested sections.
- Calibrate depth to the text: a short article gets a proportionally shorter analysis than a book chapter.

## Steps

1. Read the entire text carefully before producing any output.
2. Identify how the author establishes credibility and authority (ethos).
3. Analyze the emotional work the text performs — what feelings it activates and when (pathos).
4. Map the logical structure of the argument — the claims, evidence, and inferential moves (logos).
5. Consider the historical and cultural context that makes the argument persuasive in its moment (kairos).
6. Construct a portrait of the implied reader — who the text assumes it is speaking to.
7. Catalog specific rhetorical techniques worth studying.

## Output

Output Markdown with these sections, in this order:

```
## ETHOS (Credibility and Authority)
{how the author establishes the right to be heard: credentials (explicit or implied), personal stories and strategic vulnerability, tone, and how authority is constructed or performed; note where the ethos is strongest and where it is most precarious}

## PATHOS (Emotional Architecture)
{what emotions the text activates; map the emotional journey: which feelings are invoked, in what sequence, and what narrative or imagery does the emotional heavy lifting; what the reader is made to feel vs. what the reader is told to feel}

## LOGOS (Argument Structure)
{what claims the text makes and what evidence supports them; the key logical moves: analogy, example, appeal to authority, cause-and-effect reasoning, narrative reasoning; any logical gaps or elisions}

## KAIROS (Context and Timing)
{why this argument works in its cultural moment: what conditions — historical, social, technological, emotional — make this text persuasive now; what would have made it less persuasive fifty years ago or might make it less persuasive fifty years from now}

## AUDIENCE CONSTRUCTION
{who the implied reader is; what the text assumes about the reader's situation, values, knowledge, fears, and aspirations; who is included in "we" and who is excluded; what reader this text would fail to persuade, and why}

## NOTABLE TECHNIQUES
{specific rhetorical moves worth studying: distinctive metaphors, framing devices, narrative structure, repetition and anaphora, strategic concessions, use of questions, handling of counterarguments — for each technique, name it and point to where it appears}
```

Adapted from the Fabric pattern `lens_rhetorical`.
