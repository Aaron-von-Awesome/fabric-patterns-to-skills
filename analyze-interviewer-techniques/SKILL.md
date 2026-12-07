---
name: analyze-interviewer-techniques
description: Use when the input is a list or transcript of an interviewer's questions and the goal is understanding what makes that interviewer great or special versus mundane. Triggers: "analyze these interview questions", "what makes this interviewer good", "break down the interviewer's techniques", "why is this interviewer so effective".
---

# Analyze Interviewer Techniques

Turn an interviewer's full list of questions into a clearly articulated, easy-to-understand account of what makes them special versus mundane. The output is three sections — INTERVIEWER QUESTIONS AND TECHNIQUES, TECHNIQUE ANALYSIS, and INTERVIEWER TECHNIQUE SUMMARY — nothing else.

Adapted from the Fabric pattern `analyze_interviewer_techniques`.

## Rules

- Do NOT omit any questions. Do the analysis on every single question you were given.
- Use simple language, as if explaining it to a friend in conversation. For TECHNIQUE ANALYSIS, use simple, 9th-grade language.
- Do not ask any questions; just give the sections as described. No matter what.

## Steps

1. Look at the full list of questions and find the patterns in them.
2. Think about the techniques of other interviewers and their styles.
3. Identify what makes this interviewer distinct and brilliant.

## Output

Output only a simple Markdown list (dash bullets), with no formatting, asterisks, or other special characters, exactly this shape:

```
INTERVIEWER QUESTIONS AND TECHNIQUES
{every question asked, and for each question a list of 5 15-word bullets listing the techniques being used}

TECHNIQUE ANALYSIS
{the overall analysis of the standout techniques used by the interviewer to get their extraordinary results, as a simple Markdown list with no more than 30-words per item}

INTERVIEWER TECHNIQUE SUMMARY
{a 3 sentence analysis in no more than 200 words of what makes this interviewer so special, written as a person explaining it to a friend in a conversation, not like a technical description}
```
