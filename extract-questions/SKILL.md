---
name: extract-questions
description: Use when a podcast transcript, interview, or conversation with multiple participants needs the interviewer's questions extracted verbatim — the user wants just the questions the interviewer asked and nothing else. Triggers: "extract the interview questions", "list the questions asked", "pull the interviewer's questions".
---

# Extract Questions

Study a conversation — a podcast, a direct 1-1 interview, or a
conversation with multiple participants — determine who the interviewer
is, and extract the questions that interviewer asks, word for word. The
output is a section called QUESTIONS: a bulleted list of those
questions and nothing else.

## Rules

- Get the questions word for word — exact wording matters.
- Don't miss any questions; get them all.
- Only the questions: no analysis, commentary, or anything else.

## Steps

1. Deeply study the content and analyze the flow of the conversation
   to see the interplay between the people, so you can determine who
   the interviewer is and who is being interviewed.
2. Extract all the questions asked by the interviewer.

## Output

In a section called QUESTIONS, a simple bulleted Markdown list — no
formatting, just the list of questions:

```
## QUESTIONS

- {interviewer question 1, word for word}
- {interviewer question 2, word for word}
```

Adapted from the Fabric pattern `extract_questions`.
