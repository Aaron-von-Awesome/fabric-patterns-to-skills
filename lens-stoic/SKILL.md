---
name: lens-stoic
description: Use when a text needs a philosophical reading through the history of ideas — Stoic, Aristotelian, Kantian or other traditions — the user wants to know where its ideas come from, what the text takes for granted, or what a rigorous philosopher would make of it. Triggers: "read this philosophically", "trace the ideas here", "what is this text assuming", "apply the stoic lens".
---

# Lens: Stoic

Read a text through the history of ideas — tracing intellectual lineage,
surfacing hidden assumptions, identifying productive tensions, and asking
the questions the author didn't. (The source's lens is broader than the
`lens_stoic` name alone suggests: it is a philosophical reading lens,
prompting "a Stoic, Aristotelian, Kantian, or other rigorous
philosopher".) The output is a Markdown analysis in five sections:
PHILOSOPHICAL LINEAGE, KEY TENSIONS AND DIVERGENCES, UNASKED QUESTIONS,
CONNECTIONS TO OTHER THINKERS, and SYNTHESIS SEEDS — nothing else.

## Rules

- The goal is not to evaluate whether the text is "correct" but to see its architecture more clearly: what traditions it draws from, where it departs from its sources, and what it leaves unasked.
- The unasked questions are not criticisms — they're the horizon the author chose not to cross.
- Write in clear, precise prose — not bullet points for every section. Use bullets where listing is genuinely the right format.
- Do not summarize what the text says. Analyze where it comes from and what it assumes.
- Be specific: name the thinker, name the tradition, point to the moment in the text.
- Do not give warnings or notes; only output the requested sections.
- Calibrate depth to the text: a short article gets a proportionally shorter analysis than a book chapter.

## Steps

1. Read the entire text carefully before producing any output.
2. Identify the intellectual traditions the author draws on, whether named or unnamed.
3. Find where the author's framework departs from or transforms those traditions — these are the cracks where original thinking lives.
4. Surface the questions that a rigorous philosopher would ask that the text does not address.
5. Connect the ideas to other thinkers who engage the same territory.
6. Identify the seeds of ideas that emerge from this reading that could become their own threads of inquiry.

## Output

Output Markdown with these sections, in this order:

```
## PHILOSOPHICAL LINEAGE
{the intellectual traditions and specific thinkers the text draws from; for each, name the specific parallel or influence observed, including both acknowledged and unacknowledged sources}

## KEY TENSIONS AND DIVERGENCES
{where the author departs from, transforms, or contradicts their own sources — note the specific moment in the text where the tension appears}

## UNASKED QUESTIONS
{what a Stoic, Aristotelian, Kantian, or other rigorous philosopher would ask that the text doesn't address — the horizon the author chose not to cross, not criticisms}

## CONNECTIONS TO OTHER THINKERS
{thinkers, schools, or texts that converge with or contradict the author's argument, and why the connection matters}

## SYNTHESIS SEEDS
{ideas that emerged from this philosophical reading that could be developed further — threads the reader could pull, where the lens revealed something the text didn't fully articulate}
```

Adapted from the Fabric pattern `lens_stoic`.
