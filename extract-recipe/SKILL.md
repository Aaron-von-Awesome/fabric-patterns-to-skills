---
name: extract-recipe
description: Use when cooking content — a video transcript, blog post, or meal description — needs turned into a usable recipe, or the user wants a dish's ingredients and preparation method extracted. Triggers: "extract the recipe", "turn this into a recipe", "give me the ingredients and steps".
---

# Extract Recipe

Pull a recipe out of the source material: a short description of the
meal (at most three sentences, including — if the source material
specifies it — how hard it is to prepare, the spiciness, and how long
it takes to make), the INGREDIENTS with their measurements, and the
steps to prepare the meal. The output is Markdown with those three
parts in order — nothing else.

## Rules

- Bulleted lists only, never numbered lists — including the preparation
  steps.
- Do not start items with the same opening words.
- Do not repeat ingredients.
- Stick to the measurements; do not alter them.

## Steps

1. Extract a short description of the meal, at most three sentences.
   Include — if the source material specifies it — how hard the meal is
   to prepare, the spiciness, and how long it should take to make.
2. List the INGREDIENTS, including the measurements.
3. List the steps necessary to prepare the meal.

## Output

Markdown only, no warnings or notes, exactly this shape:

```
{meal description, at most three sentences}

INGREDIENTS
- {ingredient with measurement}
- {ingredient with measurement}

Steps
- {step to prepare the meal}
- {step to prepare the meal}
```

Adapted from the Fabric pattern `extract_recipe`.
