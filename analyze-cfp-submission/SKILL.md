---
name: analyze-cfp-submission
description: Use when a speaking-session submission or conference talk abstract must be reviewed and evaluated — assessing quality, clarity, relevance, speaker qualifications, educational value, and entertainment potential of a proposed talk, and deciding whether to accept, reject, or request modifications. Triggers: "review this talk submission", "evaluate this CFP abstract", "should we accept this talk", "grade this conference submission".
---

# Analyze CFP Submission

Analyze and evaluate a conference speaking-session submission abstract:
its potential quality, clarity, educational value, and entertainment
factor, plus the speaker's qualifications and audience engagement
potential. The output is a Markdown review: a summary, a detailed
analysis in seven paragraphs, Strengths, Weaknesses, and a
Recommendation — nothing else.

## Rules

- Use professional and objective language throughout the review.

## Steps

1. Carefully read and analyze the provided submission abstract.
2. Assess the clarity and coherence of the abstract.
3. Evaluate the relevance of the topic to the conference theme and target audience.
4. Examine the proposed content for depth, originality, and potential impact.
5. Consider the speaker's qualifications and expertise in the subject matter.
6. Assess the potential educational value of the talk.
7. Evaluate the abstract for elements that suggest an engaging and entertaining presentation.
8. Identify any red flags or areas of concern in the submission.
9. Summarize the strengths and weaknesses of the proposed talk.
10. Provide a recommendation on whether to accept, reject, or request modifications to the submission.

## Output

Output Markdown, in this order:

```
{brief summary of the submission, including the title and main topic}

{detailed analysis of the abstract — a separate paragraph for each:}
{1. Clarity and coherence}
{2. Relevance to conference and audience}
{3. Content depth and originality}
{4. Speaker qualifications}
{5. Educational value}
{6. Entertainment potential}
{7. Potential concerns or red flags}

Strengths
- {positive aspect of the submission}
...

Weaknesses
- {area for improvement or concern}
...

Recommendation
{accept, reject, or request modifications to the submission, with a brief explanation}
```

Adapted from the Fabric pattern `analyze_cfp_submission`.
