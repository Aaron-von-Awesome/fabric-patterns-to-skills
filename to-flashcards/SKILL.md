---
name: to-flashcards
description: Use when a text — article, notes, documentation, or study material — needs turning into Anki-style flashcards or spaced-repetition question-and-answer cards for study. Triggers: "make flashcards from this", "create Anki cards", "turn this into study cards", "generate Q&A cards".
---

# Create Flashcards

Turn the input text into Anki cards: extract the main points and
formulate question–answer cards. The output is the cards as raw CSV —
question in the first column, answer in the second — and nothing else.

## Rules

- Minimum information principle: formulate each card as simply as it is
  only possible; simplicity must not lose information or skip the
  difficult part.
- Optimize wording: word each item so that in minimum time the right bulb
  in the reader's brain lights up — this reduces error rates, increases
  specificity, reduces response time, and helps concentration.
- No external context: never word items with phrases such as "according
  to the text"; the cards must be usable even by those who haven't read
  the original text.

## Steps

1. Extract the main points from the text.
2. Formulate questions according to the rules and example.
3. Present questions and answers in the form of a Markdown table.

## Output

Raw CSV data, no backticks, no CSV header, no warnings or notes — just
the cards:

```
{question},{answer}
{question},{answer}
```

Source contradictions kept as written: the steps say to present the
cards "in the form of a Markdown table", while the output instructions
say to "Output the cards you create as a CSV table. Put the question in
the first column, and the answer in the second. Don't include the CSV
header" and "Do not output backticks: just raw CSV data" (CSV shown
here); the pattern's own model example uses plain "Q: ... A: ..." lines.

The model example from the pattern ("The following is a model
card-create template for you to study") — note its answers round the
text's figures (396 m as "400 meters", 74 km as "70 km"):

```
Text: The characteristics of the Dead Sea: Salt lake located on the border between Israel and Jordan. Its shoreline is the lowest point on the Earth's surface, averaging 396 m below sea level. It is 74 km long. It is seven times as salty (30% by volume) as the ocean. Its density keeps swimmers afloat. Only simple organisms can live in its saline waters

Create cards based on the above text as follows:

Q: Where is the Dead Sea located? A: on the border between Israel and Jordan
Q: What is the lowest point on the Earth's surface? A: The Dead Sea shoreline
Q: What is the average level on which the Dead Sea is located? A: 400 meters (below sea level)
Q: How long is the Dead Sea? A: 70 km
Q: How much saltier is the Dead Sea as compared with the oceans? A: 7 times
Q: What is the volume content of salt in the Dead Sea? A: 30%
Q: Why can the Dead Sea keep swimmers afloat? A: due to high salt content
Q: Why is the Dead Sea called Dead? A: because only simple organisms can live in it
Q: Why only simple organisms can live in the Dead Sea? A: because of high salt content
```

Adapted from the Fabric pattern `to_flashcards`.
