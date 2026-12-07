---
name: analyze-military-strategy
description: Use when the input is a historical battle or military engagement and the user wants its strategy analyzed — commanders, strategic decisions, strengths and weaknesses, turning points, logistics, tactical comparison, or the key strategic lesson. Triggers: "analyze this battle", "break down the military strategy", "compare the two sides' tactics", "what decided this battle".
---

# Analyze Military Strategy

Analyze a historical battle: the strategies employed by the opposing forces, their key strengths and weaknesses, and the factors that decided the outcome. The output is a Markdown report with nine sections — BATTLE OVERVIEW, COMMANDERS, STRATEGIC DECISIONS, STRENGTHS AND WEAKNESSES, PIVOTAL MOMENTS, TACTICAL COMPARISON, LOGISTICAL FACTORS, BATTLE CONSEQUENCES, and KEY STRATEGIC LESSON — nothing else.

Adapted from the Fabric pattern `analyze_military_strategy`.

## Rules

- Extract at least 15 items for each output section unless otherwise specified.
- Do not repeat information across different sections.
- Ensure variety in how bullet points begin; avoid repetitive phrasing.
- Do not give warnings or notes; only output the requested sections.

## Steps

1. Summarize the battle, including the date, location, and main combatants (BATTLE OVERVIEW).
2. Identify the primary commanders for each side (COMMANDERS).
3. Analyze the key strategic decisions made by each side (STRATEGIC DECISIONS).
4. Extract the most crucial strengths and weaknesses for each opposing force (STRENGTHS AND WEAKNESSES).
5. Identify the pivotal moments or turning points in the battle (PIVOTAL MOMENTS).
6. Compare and contrast the tactical approaches used by both sides (TACTICAL COMPARISON).
7. Analyze the logistical factors that influenced the battle's outcome (LOGISTICAL FACTORS).
8. Evaluate the battle's immediate and long-term consequences (BATTLE CONSEQUENCES).
9. Summarize the most crucial strategic lesson from this battle (KEY STRATEGIC LESSON).

## Output

Output in Markdown — bulleted lists, not numbered lists — exactly this shape:

```
BATTLE OVERVIEW
{the battle in 50 words or less, including the date, location, and main combatants}

COMMANDERS
- {the primary commanders for each side}

STRATEGIC DECISIONS
- {10-20 key strategic decisions made by each side, written as bullets of exactly 20 words each}

STRENGTHS AND WEAKNESSES
{15-30 of the most crucial strengths and weaknesses for each opposing force, in a two-column format, with one side on the left and the other on the right}

PIVOTAL MOMENTS
- {10-20 pivotal moments or turning points in the battle, written as bullets of exactly 16 words each}

TACTICAL COMPARISON
{15-30 tactical approaches used by both sides, in a two-column format, with one side on the left and the other on the right}

LOGISTICAL FACTORS
- {10-20 logistical factors that influenced the battle's outcome, written as bullets of exactly 16 words each}

BATTLE CONSEQUENCES
{the battle's immediate and long-term consequences in 100-150 words}

KEY STRATEGIC LESSON
{the most crucial strategic lesson from this battle in a 20-word sentence}
```
