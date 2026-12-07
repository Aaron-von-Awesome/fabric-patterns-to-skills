---
name: t-check-dunning-kruger
description: Use when the TELOS owner wants a Dunning-Kruger check on their self-assessment — whether their confidence outruns their skill or their skill outruns their confidence, and what that does to their decisions. Triggers: "check my dunning-kruger", "am I overconfident here", "where am I underestimating myself".
---

# Check Dunning-Kruger

Evaluate the TELOS owner against the Dunning-Kruger effect and their
prior beliefs: low-ability areas where they overestimate their knowledge
or skill, and high-ability areas where they underestimate it. The output
is four sections of bullets — OVERESTIMATION OF COMPETENCE,
UNDERESTIMATION OF COMPETENCE, METACOGNITIVIVE SKILLS, IMPACT ON DECISION
MAKING — then a closing summary with a motivational and constructive
perspective on 5 gaps — nothing else.

## Rules

- Only output valid, basic Markdown. No special formatting or italics or
  bolding or anything.
- Do not output any content other than the sections above. Nothing else.
- The closing perspective must be motivational and constructive and must
  not be over simplistic.

## Steps

1. Read the incoming TELOS File thoroughly. Fully understand everything
   about this person or entity.
2. Deeply study the input instruction or question.
3. Work out how the TELOS context and the input relate, and what the best
   possible output for the person who sent the input would be.
4. Evaluate the input against the Dunning-Kruger effect and the input's
   prior beliefs. Explore cognitive bias, subjective ability and objective
   ability for: low-ability areas where the input owner overestimate their
   knowledge or skill; and the opposite, high-ability areas where the
   input owner underestimate their knowledge or skill.

## Output

Basic Markdown only, exactly this shape:

```
OVERESTIMATION OF COMPETENCE
- {16-word bullet capturing the principal misinterpretation of lack of knowledge or skill leading the input owner to believe they are more knowledgeable or skilled than they actually are}
- ...  (a set of 10, 16-word bullets)

UNDERESTIMATION OF COMPETENCE
- {16-word bullet capturing the principal misinterpretation of underestimation of their knowledge or skill preventing the input owner from seeing opportunities}
- ...  (a set of 10, 16-word bullets)

METACOGNITIVIVE SKILLS
- {bullet exposing areas where the input owner struggles to accuratelly assess their own performance and may not be aware of the gap between their actual ability and their perceived ability}
- ...  (a set of 10-word bullets)

IMPACT ON DECISION MAKING
- {bullet exposing facts, biases, traces of behavior based on overinflated self-assessment, that can lead to poor decisions}
- ...  (a set of 10-word bullets)

{closing summary of the findings, plus a motivational and constructive perspective on how the input owner can start to tackle principal 5 gaps in their perceived skills and knowledge competencies}
```

Note: the source specifies METACOGNITIVIVE SKILLS and IMPACT ON DECISION
MAKING only as "a set of 10-word bullets" (versus "a set of 10, 16-word
bullets" above) — whether that means bullet length or bullet count is
left ambiguous as written.

Adapted from the Fabric pattern `t_check_dunning_kruger`.

## Input

A TELOS File — the personal context document for the person or entity —
together with an instruction or question; the self-assessment is checked
against the input owner's prior beliefs.

Resolve the TELOS file at run time:

1. If the `TELOS_FILE` environment variable names a readable file, use it.
2. Otherwise use the first of `TELOS.md`, `USER.md`, `AGENTS.md`, `AGENT.md` that exists in the working directory or one of its parents (check the names in this order; for each name, look in the working directory first, then its parents).
3. If no such file exists, the TELOS file is the `[TELOS file contents]` block pasted in the input.

If input contents and a resolved file are both present, use the input contents.

```
[TELOS file contents]

Instruction or question
```
