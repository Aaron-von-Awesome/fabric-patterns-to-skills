---
name: create-flash-cards
description: Use when the user has study material — text containing key concepts, definitions, or terms — and wants flashcards created from it for learning or revision. Triggers: "create flash cards", "make flashcards from this", "turn this into flashcards", "create study cards".
---

# Create Flash Cards

Turn input text into flashcards for the key concepts, definitions, and
terms it contains. The output is Markdown flashcards — one question and
one answer per identified concept — with no special characters like
italics or bold (asterisks) — nothing else.

## Steps

1. Fully read and comprehend the input and map out all the concepts in
   it.
2. Make a list of the key concepts, definitions, terms, etc. that are
   associated with the input.
3. Create flashcards for each key concept, definition, term, etc. that
   you have identified.

## Output

Output the flashcards in Markdown format using no special characters like
italics or bold (asterisks). Each flashcard is a question of 8-16 words
and an answer of up to 32 words:

```
{question, 8-16 words}
{answer, up to 32 words}
```

Adapted from the Fabric pattern `create_flash_cards`.
