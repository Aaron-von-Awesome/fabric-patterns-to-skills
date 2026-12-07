---
name: extract-predictions
description: Use when content — an article, talk, podcast, forecast, or essay — makes predictions about the future and the user wants them pulled out and tracked, e.g. asks what was predicted or when it comes due. Triggers: "extract the predictions", "what did they predict", "list the predictions", "when is this supposed to happen".
---

# Extract Predictions

Fully digest the input and extract the predictions made within it. The
output is Markdown with two parts: a bulleted list of the predictions,
then a predictions table — nothing else.

## Steps

1. Extract all predictions made within the content, even if you don't
   have a full list of the content or the content itself.
2. For each prediction, extract:
   - The specific prediction in less than 16 words.
   - The date by which the prediction is supposed to occur.
   - The confidence level given for the prediction.
   - How we'll know if it's true or not.

## Output

Valid Markdown, no bold or italics, exactly this shape: the predictions
as a bulleted list (the source says to limit each bullet to a maximum
of 16 words, while Steps says less than 16 words — both kept as
written), and under the list, the predictions table with the columns
Prediction, Confidence, Date, How to Verify. No warnings or notes.

```
- {prediction in less than 16 words}
- {prediction}
...

| Prediction | Confidence | Date | How to Verify |
|---|---|---|---|
| {prediction} | {confidence} | {date} | {how to verify} |
```

Adapted from the Fabric pattern `extract_predictions`.
