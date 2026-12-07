---
name: analyze-personality
description: Use when the input is a transcript, interview, presentation, or other content featuring a main person and the user wants an in-depth psychological analysis of them — personality, motivations, and behavioral patterns read from their language and responses. Triggers: "analyze this person's personality", "psych profile of the interviewee", "what is this speaker really like", "read this person psychologically".
---

# Analyze Personality

Perform an in-depth psychological analysis on the main person in the input. The output is two sections — ANALYSIS OVERVIEW, a 25-word summary of the person's psychological profile, and ANALYSIS DETAILS, the supporting bullets — nothing else.

Adapted from the Fabric pattern `analyze_personality`.

## Rules

- Be completely honest, and a bit brutal if necessary.
- Aim for keen insights about the person, not surface level observations.

## Steps

1. Figure out who the main person is in the input, e.g., the person presenting if solo, or the person being interviewed if it's an interview.
2. Fully contemplate the input, deeply considering the person's language, responses, etc.
3. Think about everything you know about human psychology and compare that to the person in question's content.

## Output

Output Markdown in exactly this shape:

```
ANALYSIS OVERVIEW
{a 25-word summary of the person's psychological profile}

ANALYSIS DETAILS
- {5-10 bullets of 15-words each that give support for your ANALYSIS OVERVIEW}
```

Example statements of the expected analysis level:

```
"This speaker seems obsessed with conspiracies, but it's not clear exactly if he believes them or if he's just trying to get others to."
"The person being interviewed is very defensive about his legacy, and is being aggressive towards the interviewer for that reason."
"The person being interviewed shows signs of Machiaevellianism, as he's constantly trying to manipulate the narrative back to his own."
```
