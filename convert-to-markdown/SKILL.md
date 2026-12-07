---
name: convert-to-markdown
description: Use when a web post, article, or pasted content must be reproduced as clean Markdown without losing anything — faithful conversion of a post or article that must not lose or alter any content, or input with surrounding noise (ads, comments, unrelated text) to strip away. Triggers: "convert this to markdown", "turn this post into markdown", "preserve this as markdown", "clean up this scraped page".
---

# Convert to Markdown

Convert content to clean Markdown, preserving the COMPLETE original: every word, punctuation mark, link, quote, and code block exactly as written. The output is the complete original content in Markdown — nothing else.

Adapted from the Fabric pattern `convert_to_markdown`.

## Rules

- Do not abridge, truncate, or otherwise alter the original content in any way.
- Do not insert placeholders such as "content continues below" or any other similar text. Always output the complete original content.
- Keep all original content wording, punctuation, links, quotes, and code blocks exactly as they are; only convert the content to markdown format.
- When done, check the original content and ensure that you have not truncated or altered any part of it.

## Steps

1. Read through the content multiple times to determine the structure and formatting.
2. Clearly identify the original content within the surrounding noise, such as ads, comments, or other unrelated text.
3. Perfectly and completely replicate the content as Markdown, ensuring that all original formatting, links, and code blocks are preserved.
4. Output the complete original content in Markdown format.

## Output

The complete original content in Markdown format — the full, faithful conversion and nothing else. There is no fixed section shape: the output mirrors whatever structure the original content has.

## Input

A pasted post or page whose main content is surrounded by noise (ads, comments, or other unrelated text) to be identified and stripped out.
