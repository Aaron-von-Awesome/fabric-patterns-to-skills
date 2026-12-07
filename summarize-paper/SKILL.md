---
name: summarize-paper
description: Use when the full text of an academic or research paper needs an accessible technical summary — the user pastes a paper and wants to understand what it does, what's new about it, and where it falls short, without wading through jargon. Triggers: "summarize this paper", "summarize this research paper", "break down this paper's technical approach".
---

# Summarize Paper

Review the full text of an academic paper and summarize its technical
approach. The output is a seven-part Markdown summary — title and
authors, main goal and fundamental concept, technical approach,
distinctive features, experimental setup and results, advantages and
limitations, conclusion — nothing else.

## Rules

- State the core idea or hypothesis in simple, accessible language; avoid
  delving into complex jargon or highly technical details that might
  obscure understanding.
- Present advantages and limitations together, providing a balanced view
  of the approach's efficacy and applicability.
- Only use the headers provided in the output recipe.
- Only output the summary itself and nothing else — no preamble or notes
  (the source calls the output "the prompt" and notes it might be sent
  directly into an LLM).

## Output

Clear, human-readable Markdown, exactly this shape:

```
**Title and authors of the Paper:**
{title and authors of the paper}

**Main Goal and Fundamental Concept:**
{primary objective of the research, and the core idea or hypothesis underpinning the study, in simple, accessible language}

**Technical Approach:**
{detailed explanation of the methodology: how the study was conducted, including specific techniques, models, or algorithms employed}

**Distinctive Features:**
{what sets this research apart: novel techniques, unique applications, or innovative methodologies}

**Experimental Setup and Results:**
{experimental design and data collection process, plus the results or key findings and significant outcomes}

**Advantages and Limitations:**
{strengths and benefits over existing methods, plus limitations or potential drawbacks, balanced}

**Conclusion:**
{key points on the technical approach, uniqueness, and comparative advantages and limitations, clear and succinct}
```

Adapted from the Fabric pattern `summarize_paper`.

## Input

The complete text of the paper — the full paper, not an abstract or
excerpt.
