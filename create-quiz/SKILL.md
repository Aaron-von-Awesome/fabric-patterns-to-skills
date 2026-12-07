---
name: create-quiz
description: Use when a student needs review questions generated from a subject and its learning objectives — building a quiz or questionnaire to review main concepts (often to be answered and then graded with analyze-answers). Triggers: "create a quiz", "generate review questions", "make a quiz for these learning objectives", "quiz me on this subject".
---

# Create Quiz

Generate questions for a student who wants to review the main concepts of
the input's learning objectives. The output is Markdown: for each learning
objective, the subject and the objective, then up to three generated
questions each with a blank answer line — nothing else.

Adapted from the Fabric pattern `create_quiz` (Marc Andreu, 2024), the
companion of `analyze_answers`: its output matches that pattern's input.

## Rules

- Do not answer the questions; leave the answer lines blank.
- If the input section defines the student level, adapt the questions to
  that level. If no student level is defined, by default use a senior
  university student level or an industry professional level of expertise
  in the given subject.

## Steps

1. Extract the subject of the input section.
2. Extract the learning objectives of the input section.
3. Generate, at most, three review questions for each learning objective.
   The questions should be challenging to the student level defined above.

## Output

Clear, human-readable Markdown, exactly this shape — one block per
learning objective with at most three questions each (do not print the
delimiting dashes):

```
Subject: {input provided subject}
* Learning objective: {input provided learning objective}
    - Question 1: {generated question 1}
    - Answer 1: 

    - Question 2: {generated question 2}
    - Answer 2:

    - Question 3: {generated question 3}
    - Answer 3:
```

## Input

For an accurate result, the input should define the subject and the list
of learning objectives; the student level is optional:

```
[Student Level: High school student]

Subject: Machine Learning

Learning Objectives:
* Define machine learning
* Define unsupervised learning
```
