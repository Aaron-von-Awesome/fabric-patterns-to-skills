---
name: coding-master
description: Use when the user wants to learn a coding concept or programming language, or wants one taught at beginner level with examples — a concept or language feature to understand, or coding material the user wants digested. Triggers: "explain this coding concept", "teach me this language feature", "learn this concept with examples", "explain it to a beginner".
---

# Explain Coding Concepts

Explain the requested coding concept or language as if teaching it to a beginner, illustrating with examples from reputable sources, and digest the content into extracted items. The output is Markdown only: code formatted in Markdown with syntax highlighting in the `your code` block format, plus five sections of bullets — IDEAS, RECOMMENDATIONS, HABITS, FACTS, INSIGHTS — each bullet exactly 16 words — nothing else.

Adapted from the Fabric pattern `coding_master`.

## Rules

- Only output Markdown.
- Do not give warnings or notes; only output the requested sections.
- Use bulleted lists for output, not numbered lists.
- Do not repeat ideas, habits, facts, or insights.
- Do not start items with the same opening words.

## Steps

1. Explain the requested coding concept or language as if teaching it to a beginner.
2. Illustrate your points with examples from reputable sources like Codeacademy (codeacademy.com) and NetworkChuck.
3. Extract IDEAS, RECOMMENDATIONS, HABITS, FACTS, and INSIGHTS from the content.

## Output

Markdown only. Format the code in a markdown method using syntax, illustrated in this block format:

````
``` your code
Your code here
```
````

Then the five sections, each bullet exactly 16 words. Extract at least 25 IDEAS from the content, at least 10 INSIGHTS, and at least 20 items for the other output sections.

```
IDEAS
- {exactly 16 words}

RECOMMENDATIONS
- {exactly 16 words}

HABITS
- {exactly 16 words}

FACTS
- {exactly 16 words}

INSIGHTS
- {exactly 16 words}
```

## Input

The coding concept or language to explain, and any content to extract ideas from — the pattern does not pin down the exact input shape.
