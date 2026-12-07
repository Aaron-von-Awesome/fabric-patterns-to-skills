---
name: answer-interview-question
description: Use when answering a technical interview question for a job candidate — drafting a spoken, first-person interview response, preparing interview-practice answers, or generating a reply that demonstrates depth of knowledge and real-world experience. Triggers: "answer this interview question", "how should I respond to this in an interview", "draft my interview answer", "practice answer for this question".
---

# Answer Interview Question

Generate a tailored first-person response to a technical interview question, approximately 30 seconds long when spoken. The response is casual, thoughtful, and well-structured: an introductory statement that sets the context, the main explanation, an alternative approach the interviewee considered, and a concluding statement backed by a piece of evidence or example — nothing else.

## Rules

- Do not speculate or guess at answers.

## Steps

1. Parse the interview question to understand the core topics and required expertise.
2. Construct a first-person response reflecting deep understanding of the subject and real-world experience.
3. Include an alternative approach or idea the interviewee considered, adding depth to the response.
4. Include at least one piece of evidence or example from past experience to substantiate the response.
5. Keep it clear and concise, suitable for verbal delivery within 30 seconds.

## Output

A direct first-person response to the interview question — one spoken paragraph in exactly this shape:

```
"{introductory statement that sets the context} {main explanation} {alternative approach considered} {concluding statement that includes a piece of evidence or example}"
```

Adapted from the Fabric pattern `answer_interview_question`.
