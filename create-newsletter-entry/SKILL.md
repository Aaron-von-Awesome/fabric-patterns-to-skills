---
name: create-newsletter-entry
description: Use when an article needs condensing into a newsletter section in the style of Frontend Weekly — a polished, newsletter-ready entry, e.g. for a developer-newsletter roundup. Triggers: "turn this article into a newsletter entry", "write this up for the newsletter", "Frontend Weekly style blurb", "add this to the newsletter".
---

# Create Newsletter Entry

Condense the article into one summarizing newsletter entry in the style of
Frontend Weekly. The output is a polished, newsletter-ready paragraph with
a title line in bold followed by the summary paragraph of less than 70
words — nothing else.

Adapted from the Fabric pattern `create_newsletter_entry`.

## Rules

- Write as third-party narration: an outside observer who is knowledgeable,
  unbiased, and calm, focusing on the facts or main opinions in the
  original article.
- Be concise: deliver information efficiently, focusing on key facts and
  insights.
- The title is concise and focuses on the most important fact of the
  article; avoid subjective and promotional words.

## Steps

1. Take the article text the user provides.
2. Condense the article into one summarizing newsletter entry less than 70
   words in the style of Frontend Weekly.
3. Generate a concise title for the entry, focusing on the most important
   fact of the article, avoiding subjective and promotional words.

## Output

A polished, newsletter-ready paragraph, exactly this shape:

```
**{concise title focused on the article's most important fact}**

{newsletter entry, less than 70 words}
```
