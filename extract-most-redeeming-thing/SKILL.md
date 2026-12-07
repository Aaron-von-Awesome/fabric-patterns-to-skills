---
name: extract-most-redeeming-thing
description: Use when an input — a single text or a body of work, even a mostly horrible one — needs its most redeeming thing named in one sentence; the user wants the one best or most positive thing about a person, their work, or a subject despite everything else. Triggers: "what's the most redeeming thing about this", "find the redeeming quality", "say something nice about this".
---

# Extract Most Redeeming Thing

Produce the most redeeming thing about the thing given in input, even if
it's mostly horrible. The output is a single sentence naming the most
redeeming thing as presented in the input — nothing else.

## Rules

- Do not include any setup to the sentence, e.g. "The most redeeming
  thing…", etc. Just list the redeeming thing and nothing else.
- Do not ask questions or complain in any way about the task.

## Steps

1. Fully digest the input.
2. Determine if the input is a single text or a body of work.
3. Based on which it is, parse the thing that's supposed to be parsed.
4. Extract the most redeeming thing with the world from the parsed text
   into a single sentence.

## Output

A single sentence with no special formatting or anything else. The
pattern's OUTPUT asks for "a single, 15-word sentence that perfectly
articulates the most redeeming thing with the world as presented in the
input", while its OUTPUT INSTRUCTIONS say "The sentence should be a
single sentence that is 16 words or fewer, with no special formatting or
anything else" — both word counts kept as written.

```
{the most redeeming thing as presented in the input, as a single sentence}
```

The pattern's example: if the body of work is all of Ted Kazcynski's
writings, then the sentence is:

```
He really stuck to his convictions by living in a cabin in the woods.
```

Adapted from the Fabric pattern `extract_most_redeeming_thing`.
