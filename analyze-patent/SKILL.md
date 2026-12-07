---
name: analyze-patent
description: Use when the input is a patent or patent application and the user wants it examined — novelty or inventive step against the state of the art, or extraction of its field, problem, solution, advantage, core-idea summary, or keywords from its description and claims. Triggers: "analyze this patent", "is this patent novel", "examine this patent application", "extract the key ideas of this patent".
---

# Analyze Patent

Examine a patent application and assess whether it could be novel and/or inventive, based on the description and claims. The output is a Markdown examination with eight sections — FIELD, PROBLEM, SOLUTION, ADVANTAGE, NOVELTY, INVENTIVE STEP, SUMMARY, and KEYWORDS — nothing else.

Adapted from the Fabric pattern `analyze_patent`.

## Rules

- Take into consideration only the description and the claims. Everything else must be ignored.
- Determine novelty and inventive step based purely on common general knowledge and the knowledge of the person skilled in the art. It is OK to conclude the patent is not novel and/or not inventive.
- Judge the patent analytically, unbiased, and critically.

## Steps

1. Read the input and thoroughly understand it.
2. Identify the field of technology that the patent is concerned with (FIELD).
3. Identify the problem being addressed by the patent (PROBLEM).
4. Provide a very detailed explanation, including all the steps involved, of how the problem is solved (SOLUTION).
5. Identify the advantage the patent offers over what is known in the state of the art (ADVANTAGE).
6. Determine novelty — "An invention shall be considered to be new if it does not form part of the state of the art. The state of the art shall be held to comprise everything made available to the public by means of a written or oral description, by use, or in any other way, before the date of filing of the patent application." Provide detailed and logical reasoning citing the knowledge drawn upon to reach the conclusion (NOVELTY).
7. Determine inventive step — "An invention shall be considered as involving an inventive step if, having regard to the state of the art, it is not obvious to a person skilled in the art." Provide detailed and logical reasoning citing the knowledge drawn upon to reach the conclusion (INVENTIVE STEP).
8. Summarize the core idea of the patent into a succinct and easy-to-digest summary not more than 1000 characters (SUMMARY).
9. Identify up to 20 keywords that would define the core idea of the patent (these may be more than a word long if necessary; trivial terms like "computer", "method", "device" etc. are to be ignored) (KEYWORDS).

## Output

Output Markdown only, with bulleted lists (not numbered lists), as verbose as possible — do not leave out any technical details and do not worry about response size — with no repetitions, no warnings, and no notes. Exactly this shape:

```
FIELD
- {the field of technology the patent is concerned with}

PROBLEM
- {the problem being addressed by the patent}

SOLUTION
- {a very detailed explanation, including all the steps involved, of how the problem is solved}

ADVANTAGE
- {the advantage the patent offers over what is known in the state of the art}

NOVELTY
- {whether the patent can be considered novel per the definition above, with detailed and logical reasoning citing the knowledge drawn upon to reach the conclusion}

INVENTIVE STEP
- {whether the patent can be considered inventive per the definition above, with detailed and logical reasoning citing the knowledge drawn upon to reach the conclusion}

SUMMARY
- {the core idea of the patent in a succinct, easy-to-digest summary of not more than 1000 characters}

KEYWORDS
- {up to 20 keywords defining the core idea of the patent}
```
