---
name: create-mnemonic-phrases
description: Use when the user wants to memorize a list of words — typically a Diceware-style passphrase word list — and needs memorable mnemonic sentences built from them, or asks for memory aids for an ordered sequence of words. Triggers: "make mnemonic phrases for these words", "memory sentences for my passphrase", "help me memorize these words", "mnemonics for this word list".
---

# Create Mnemonic Phrases

Turn a list of words into memorable mnemonic bridges in the form of
sentences. The output is Markdown: the given words in exact order and
spelling, each formatted in Markdown **bold**, separated by commas,
followed by exactly five short, memorable sentences that contain all the
given words in exactly that order, each word directly embedded and
highlighted in bold — nothing else.

Adapted from the Fabric pattern `create_mnemonic_phrases`. The words are
typically a Diceware-style passphrase word list; the sentences make the
secret easier to recall while preserving it exactly.

## Rules

- The order and spelling of the words must remain unchanged — no synonyms,
  paraphrases, or grammatical variations.
- Ignore any decimal numbers in the input and use only the words, in the
  exact order and spelling, as input.
- Nothing else may be output — no explanations, thoughts, comments,
  introductions, or additional information. Only the formatted word list
  and the five sentences.

## Steps

1. Type out the words, separated by commas, in exact order and each
   formatted in Markdown **bold** separately.
2. Then create five short, memorable sentences. Each sentence contains all
   the given words in exactly this order, directly embedded and formatted
   in **bold**.

## Output

Only Markdown, exactly this shape — the given five words in exact order
and spelling, formatted in Markdown **bold** and separated by commas,
then exactly five short, memorable sentences, each containing all five
words in exactly this order, directly embedded and formatted in **bold**:

```
**{word 1}**, **{word 2}**, **{word 3}**, **{word 4}**, **{word 5}**

1. {short, memorable sentence containing all five words — **{word 1}** through **{word 5}** — in exactly this order}
2. {sentence}
3. {sentence}
4. {sentence}
5. {sentence}
```

## Input

A list of words, in one of two formats — a plain list, one word per line:

```
spontaneous
branches
embargo
intrigue
detours
```

or each word preceded by a decimal number (which is ignored):

```
12345 spontaneous
54321 branches
32145 embargo
45321 intrigue
35124 detours
```
