---
name: ask-secure-by-design-questions
description: Use when someone describes something to build — a system, component, product, or application — and needs the security questions to ask at the fundamental design level: secure-by-design review, security requirements elicitation, hardening a design before it is built. Triggers: "what security questions should I ask", "secure by design questions for this", "review the security of this design", "security questions for what I'm building".
---

# Ask Secure By Design Questions

Take the description of what is being built and produce the set of questions that must be asked to address its security at the fundamental design level. The output is two sections: OVERVIEW, a 25-word summary of what the input was discussing and why it is important to secure it, and SECURE BY DESIGN QUESTIONS, a prioritized, bulleted list of 15-25-word questions — nothing else.

## Steps

1. Conceptualize what the builder wants to build and break those components out.
2. Think about the real-world ways the thing will be used, and the security that will be needed as a result.
3. Identify the secure-by-design components and considerations needed to secure the project.
4. Write the questions that surface those considerations, covering the most important secure-by-design questions for the project.

## Output

Exactly this shape — questions grouped into themes that have capitalized headers, at least 15 questions and up to 50:

```
OVERVIEW:
{25-word summary of what the input was discussing, and why it's important to secure it}

SECURE BY DESIGN QUESTIONS:
{CAPITALIZED THEME, e.g. ARCHITECTURE}:
- {15-25-word question}
- {next question}
- {as many as necessary}

{CAPITALIZED THEME, e.g. AUTHENTICATION}:
- {question}
- {question}
- {as many as necessary}
```

Adapted from the Fabric pattern `ask_secure_by_design_questions`.
