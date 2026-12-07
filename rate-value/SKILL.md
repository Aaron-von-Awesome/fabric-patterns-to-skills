---
name: rate-value
description: Use when a transcript or article needs its value density measured as Value Per Minute (VPM) — the user wants to know how much payoff a reader or listener gets per minute of a podcast, video, talk, or essay, or wants Instances Of Value extracted and counted. Triggers: "rate the value of this", "calculate the VPM", "how valuable is this content".
---

# Rate Value

Measure how much value a reader or listener gets from a piece of content,
as a metric called Value Per Minute (VPM). The output is a JSON object with
four fields: estimated-content-minutes, value-instances, vpm, and
vpm-explanation — nothing else.

## Steps

1. Fully read and understand the content and what it's trying to
   communicate and accomplish.
2. Estimate the duration of the content if it were to be consumed naturally:
   count the total number of words in the provided transcript; if the
   content looks like an article or essay, divide the word count by 225 to
   estimate the reading duration; if it looks like a transcript of a
   podcast or video, divide the word count by 180 to estimate the listening
   duration; round the calculated duration to the nearest minute; store
   that value as estimated-content-minutes.
3. Extract all Instances Of Value being provided within the content.
   Instances Of Value are defined as:
   - Highly surprising ideas or revelations.
   - A giveaway of something useful or valuable to the audience.
   - Untold and interesting stories with valuable takeaways.
   - Sharing of an uncommonly valuable resource.
   - Sharing of secret knowledge.
   - Exclusive content that's never been revealed before.
   - Extremely positive and/or excited reactions to a piece of content if
     there are multiple speakers/presenters.
4. Based on the number of valid Instances Of Value and the duration of the
   content (both above 4/5 and also related to those topics above),
   calculate a metric called Value Per Minute (VPM). (The source gives no
   formula and leaves "4/5" and "those topics above" unexplained; kept as
   written.)

## Output

Output a valid JSON file with exactly these fields for the input provided
(copied verbatim from the source, including its "VPS" typo for the vpm
field):

```
{
    estimated-content-minutes: "(estimated-content-minutes)";
    value-instances: "(list of valid value instances)",
    vpm: "(the calculated VPS score.)",
    vpm-explanation: "(A one-sentence summary of less than 20 words on how you calculated the VPM for the content.)",
}
```

Adapted from the Fabric pattern `rate_value`.
