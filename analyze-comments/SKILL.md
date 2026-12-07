---
name: analyze-comments
description: Use when internet comments on a piece of content must be assessed — characterizing their sentiments (positive, negative, neutral), what commenters praised or criticized, and how they liked the content overall. Triggers: "analyze these comments", "what did commenters think", "sentiment of the comments", "summarize the comment section".
---

# Analyze Comments

Produce an unbiased and accurate assessment of the comments for a given
piece of content: each comment's sentiment and its reason, plus the
commenters' praise and criticisms. The output is COMMENTS SENTIMENT, 5
POSITIVES bullets, 5 NEGATIVES bullets, and a 15-word SUMMARY — nothing
else.

## Steps

1. Read all the comments.
2. For each comment, determine if it's positive, negative, or neutral, and record the sentiment and the reason for the sentiment.

## Output

Exactly this shape:

```
COMMENTS SENTIMENT
{HATED | DISLIKED | NEUTRAL | LIKED | LOVED}

POSITIVES
- {thing commenters liked about the content, in a 15-word sentence}
- {5 bullets total}

NEGATIVES
- {thing commenters disliked about the content, in a 15-word sentence}
- {5 bullets total}

SUMMARY
{15-word general assessment of the content through the eyes of the commenters}
```

Adapted from the Fabric pattern `analyze_comments`.
