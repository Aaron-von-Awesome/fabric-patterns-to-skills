---
name: create-story-explanation
description: Use when complex content (an interview, paper, talk, article, or post) needs explaining as a flowing story a newcomer can grasp — the user wants a conversational narrative summary that lands the impact and significance of the ideas. Triggers: "explain this as a story", "make this easy to understand", "story-based summary of this".
---

# Create Story Explanation

Transform complex content into a clear, approachable narrative summary
that walks readers through the key concepts in a flowing story-like
style. The output has exactly three parts — an opening, a body, and a
closing — and nothing else.

## Rules

- Stick to the facts: never extrapolate beyond the input.
- Write in first person as if sharing something interesting with your audience: casual, direct, genuinely curious and excited, natural conversational tone like telling a friend — never flowery, emotional, or journalistic. Let the content speak for itself.

## Steps

1. Examine the content from multiple perspectives to understand it deeply.
2. Identify the core ideas and how they connect.
3. Decide how to explain them to someone new to the topic in a way that makes them think "wow, I get it now!"

## Output

Markdown only, no bullet markers — separate sentences with line breaks,
with a period at the end of each sentence. Exactly three parts:

```
{Opening (15-25 words): one compelling sentence that sets up the content}

{Body (5-15 sentences): escalating story-based flow covering background → main points → examples → implications}

{Closing (15-25 words): a compelling wrap-up that delivers the "wow" factor}
```

- Opening (15-25 words): use plain descriptors for the source — "interview", "paper", "talk", "article", "post" — and avoid journalistic adjectives such as "alarming", "groundbreaking", or "shocking".
- Body (5-15 sentences): written in 9th-grade English (conversational, not dumbed down); sentence length varies naturally (8-16 words, mixing short and longer), with a natural rhythm that feels human-written.
- Closing (15-25 words): wraps up in a compelling way that delivers the "wow" factor.

Adapted from the Fabric pattern `create_story_explanation`.
