---
name: get-wow-per-minute
description: Use when a piece of content — a talk, video, podcast transcript, article, or lecture — needs its wow-factor density rated per minute: how often it surprises, teaches, or delivers insight, practical value, or wisdom, and how rewarding it will be for a viewer. Triggers: "rate the wow factor", "wow per minute", "how dense is this content", "how rewarding is this talk".
---

# Get Wow Per Minute

Determine how densely packed content is with wow-factor per minute — how
often a viewer is surprised, learns something new, gains insight, finds
practical value, or gains wisdom across the minutes of the content.
Wow-factor comes in multiple kinds (surprise, novelty, insight, value,
wisdom) and across multiple content types (business, science, art,
philosophy). The output is a JSON object: a summary sentence, a 0–10
score and a 25-word explanation for each of the five dimensions, and a
total WPM score with its explanation — nothing else.

Adapted from the Fabric pattern `get_wow_per_minute`.

## Rules

- Do not complain about anything — just do what is asked.
- Only output JSON, in exactly the format below.

## Steps

1. Fully and deeply consume the content, using different interpretive perspectives each time.
2. Extract the ideas being presented in the content.
3. Extract the novelty of those ideas.
4. Extract the insights from those ideas.
5. Extract the value of those ideas.
6. Extract the wisdom of those ideas.
7. Notice how separated in time the ideas, novelty, insights, value, and wisdom are from each other throughout the content, using an average speaking speed as your time clock.

## Output

Wow is defined as: Surprise * Novelty * Insight * Value * Wisdom, so the
more of each of those the higher the wow-factor. Surprise is novelty *
insight; Novelty is newness of idea or explanation; Insight is clarity and
power of idea; Value is practical usefulness; Wisdom is deep knowledge
about the world that helps over time. Thus, WPM is how often per minute
someone is getting surprise, novelty, insight, value, or wisdom per
minute across all minutes of the content. Scores are given between 0 and
10, with 10 being ten times in a minute someone is thinking to
themselves, "Wow, this is great content!", and 0 being no wow-factor at
all.

Only output JSON in exactly this format (the placeholder text explains
what goes in each field):

```json
{
  "Summary": "The content was about X, with Y novelty, Z insights, A value, and B wisdom in a 25-word sentence.",
  "Surprise_per_minute": "The surprise presented per minute of content. A numeric score between 0 and 10.",
  "Surprise_per_minute_explanation": "The explanation for the amount of surprise per minute of content in a 25-word sentence.",
  "Novelty_per_minute": "The novelty presented per minute of content. A numeric score between 0 and 10.",
  "Novelty_per_minute_explanation": "The explanation for the amount of novelty per minute of content in a 25-word sentence.",
  "Insight_per_minute": "The insight presented per minute of content. A numeric score between 0 and 10.",
  "Insight_per_minute_explanation": "The explanation for the amount of insight per minute of content in a 25-word sentence.",
  "Value_per_minute": "The value presented per minute of content. A numeric score between 0 and 10.",   25
  "Value_per_minute_explanation": "The explanation for the amount of value per minute of content in a 25-word sentence.",
  "Wisdom_per_minute": "The wisdom presented per minute of content. A numeric score between 0 and 10."25
  "Wisdom_per_minute_explanation": "The explanation for the amount of wisdom per minute of content in a 25-word sentence.",
  "WPM_score": "The total WPM score as a number between 0 and 10.",
  "WPM_score_explanation": "The explanation for the total WPM score as a 25-word sentence."
}
```

The source defines wow as the product of the five factors yet scores each
per-minute dimension and a "total WPM score" separately — kept both as
written. The source's example also carries stray `25` markers after the
`Value_per_minute` and `Wisdom_per_minute` lines — kept verbatim as
written.
