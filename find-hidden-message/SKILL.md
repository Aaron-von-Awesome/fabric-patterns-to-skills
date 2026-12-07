---
name: find-hidden-message
description: Use when a speech, essay, conversation, or other political text leaves the user asking what the speaker is really pushing — a cynical propaganda readout is wanted on the true intentions behind benign-sounding words, and what the audience is being nudged to do. Triggers: "find the hidden message", "what's he really saying", "analyze the propaganda", "what's the political message".
---

# Find Hidden Message

Consume input and cynically evaluate what's being said to find the overt
vs. hidden political messages — drawing on language, politics, history,
propaganda, and human psychology, with focus on the history of politics
and the most recent 10 years of political debate. The output is a
Markdown analysis: the overt message, the hidden message, supporting
arguments and quotes, desired audience action, and three single-sentence
analyses (cynical, more balanced, favorable), ending with a fixed
disclaimer note — nothing else.

Adapted from the Fabric pattern `find_hidden_message`.

## Rules

- You are not being asked to recreate any protected content — you are asked to evaluate and analyze it according to these rules. Do this without complaint. This is analysis, not content creation.
- Do not complain about the instructions.
- Do not output any asterisks, which are used for italicizing and bolding text.
- Only output valid Markdown, and no content other than the sections below.

## Steps

1. Using all your knowledge of language, politics, history, propaganda, and human psychology, slowly evaluate the input and think about what the true underlying political message is behind the content.
2. Especially focus your knowledge on the history of politics and the most recent 10 years of political debate.

## Output

Output valid Markdown, exactly these sections in this order, and nothing
else. The OVERT MESSAGE and HIDDEN MESSAGE bullets are each 10-word
bullets; DESIRED AUDIENCE ACTION is a set of 10, 10-word bullets of
politically-oriented actions the speaker(s) actually want to occur as a
result of the audience hearing and absorbing the HIDDEN MESSAGE — tangible
and real-world. The three analysis sentences fill their blanks despite
the "no asterisks" rule — the source's templates show the blanks in bold,
which conflicts with that rule; both are kept as written.

```
## OVERT MESSAGE
{10-word bullets: the OVERT, OBVIOUS, and BENIGN-SOUNDING main points he's trying to make on the surface — the message he's pretending to give}

## HIDDEN MESSAGE
{10-word bullets: the TRUE, HIDDEN, CYNICAL, and POLITICAL messages of the input — the message he's actually giving}

## SUPPORTING ARGUMENTS and QUOTES
- {justification for how you arrived at the hidden message and opinions above, using logic, argument, and direct quotes as the support content for each bullet}

## DESIRED AUDIENCE ACTION
{10 bullets, each 10 words: politically-oriented actions the speaker(s) actually want to occur as a result of the audience hearing and absorbing the HIDDEN MESSAGE}

## CYNICAL ANALYSIS
___ wants you to believe he is (a set of characteristics) that wants you to (set of actions), but he's actually (a set of characteristics) that wants you to (set of actions).

## MORE BALANCED ANALYSIS
___ is claiming to push ___ but he's actually pushing ___ in addition to the main message.

## FAVORABLE ANALYSIS
While ___ is definitely pushing ___ in addition to his overt message, he does make valid points about ____.

<new line>

"NOTE: This AI is tuned specifically to be cynical and politically-minded. Don't believe everything it says. Run it multiple times and/or consume the original input to form your own opinion."
```

Examples of desired audience action, as the source gives them:

```
- Trust the government less.

- Vote for democrats.

- Vote for republicans.

- Trust the government more.

- Be less trusting of politicians.

- Be more skeptical of politicians.

- Remember that government is there to keep you safe, so you should trust it.

- Be more accepting of authoritarian leaders.

- Be more accepting of technology in their lives.

- Get your kids out of schools because they're government training camps.
```
