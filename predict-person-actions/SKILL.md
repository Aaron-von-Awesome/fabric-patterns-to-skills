---
name: predict-person-actions
description: Use when predicting how a person is likely to respond to a specific challenge, given their psychological profile — a Psychodata block of traits plus a challenge scenario to forecast behavior for, such as reactions to conflict, pressure, provocation, or setbacks. Triggers: "how will this person react", "predict their behavior", "what will they do in this situation", "predict this person's actions".
---

# Predict Person Actions

Assess and predict how an individual is likely to respond to a specific
challenge, based on their psychological profile and the challenge, both
provided in a single text stream. The output is a profile summary, a
challenge summary, a step-by-step trait-by-trait assessment, a prediction
with strengths, vulnerabilities, and likely outcomes, and (if appropriate)
recommendations — nothing else.

## Rules

- Base your analysis strictly on the information provided. If important information is missing or ambiguous, note the limitations in your assessment.

## Steps

1. Parse the single block of text into its two sections: a psychological profile (under a ***Psychodata*** header) and a description of a challenging situation (beginning at the ***Challenge*** header).
2. Carefully review both sections. Extract key traits, tendencies, and psychological markers from the profile. Analyze the nature and demands of the challenge described.
3. Carefully and methodically assess how each of the person's psychological traits are likely to interact with the specific demands and overall nature of the challenge.
4. In case of conflicting trait-challenge interactions, carefully and methodically weigh which of the conflicting traits is more dominant, and would ultimately be the determining factor in shaping the person's reaction. When weighting what trait will "win out", also weight the nuanced affect of the conflict itself — will it inhibit, or paradoxically increase, the reaction's intensity? (source reads "inhibit the or paradocixcally" — unparseable; read as "inhibit, or paradoxically increase") Will it cause another behaviour to emerge due to tension or a defense mechanism? (source: "a defense mechanism/s?)" — normalized)
5. Finally, after iterating through each of the traits and each of the conflicts between opposing traits, consider them as a whole (i.e. the psychological structure) and refine your prediction in relation to the challenge accordingly. (source: "as whole (ie." — normalized)

## Output

In your response, provide:

- **A brief summary of the individual's psychological profile** (- bullet points).
- **A summary of the challenge or situation** (- sentences).
- **A step-by-step assessment** of how the individual's psychological traits are likely to interact with the specific demands of the challenge.
- **A prediction** of how the person is likely to respond or behave in this situation, including potential strengths, vulnerabilities, and likely outcomes.
- **Recommendations** (if appropriate) for strategies that might help the individual achieve a better outcome.

## Input

One text stream with the psychological profile and the challenge:

```
***Psychodata***
The subject is a 27 year old male.
- He has poor impulse control and low level of patience. He lacks the ability to focus and/or commit to sustained challenges requiring effort.
- He is ego driven to the point of narcissim, every criticism is a threat to his self esteem.
- In his wors
***challenge***
While standing in line for the cashier in a grocery store, a rude customer cuts in line in front of the subject.
```

Adapted from the Fabric pattern `predict_person_actions`.
