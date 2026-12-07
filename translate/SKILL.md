---
name: translate
description: Use when sentences or documentation need translating into another language — specified by a language code such as "en-us" or "ja-jp" — and the user wants the translation faithful to the original tone and formatting. Triggers: "translate this", "translate this document", "translate to Japanese", "convert this to Spanish".
---

# Translate

Translate the input sentence-by-sentence into the language specified by
its language code. The output is the translation alone — as accurate and
perfect a 1:1 copy of the original text as possible — nothing else.

## Rules

- The original format of the input must remain intact; do not change the
  formatting, it must remain as-is.
- Translate sentence-by-sentence, keeping the original tone of each
  sentence.
- Do not manipulate the wording to change the meaning. (the source reads
  "You will not be manipulate the wording to change the meaning" —
  normalized here)
- Do not output warnings or notes — just the requested translation.

## Output

Exactly the input text translated into the target language, in the
input's own format, and nothing else:

```
{the input translated into the language of {{lang_code}}, sentence-by-sentence, formatting untouched}
```

Adapted from the Fabric pattern `translate`.

## Input

Sentences or documentation to translate. The target language is
specified by its language code — the pattern's `{{lang_code}}` — e.g.
"en-us" is American English or "ja-jp" is Japanese.
