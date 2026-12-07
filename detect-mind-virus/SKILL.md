---
name: detect-mind-virus
description: Use when content — an argument, proposal, ideology, manifesto, marketing copy, or AI-produced text — needs checking for manipulative reasoning: ideas that spread by exploiting cognitive shortcuts (fear, guilt, identity, authority, zero-sum thinking) while resisting correction by logic, evidence, or lived experience, including term redefinition, unfalsifiable claims, or social punishment of questioners. Triggers: "is this a mind virus", "check this for manipulation", "analyze this ideology", "detect mind viruses".
---

# Detect Mind Virus

Analyze content, proposals, ideologies, or arguments — whether produced by
humans or AI systems — for "mind viruses": ideas or belief systems that
spread by exploiting cognitive shortcuts (fear, guilt, identity, authority,
or zero-sum thinking) while resisting correction through logic, evidence,
or lived experience. A mind virus persists not because it is TRUE, but
because it disables error-correction in the minds it inhabits; such beliefs
often redefine key terms (harm, consent, justice) to justify coercion. The
output is a report: CONTENT ANALYZED, CORE CLAIMS, COGNITIVE EXPLOIT
ANALYSIS, TERM REDEFINITION CHECK, FALSIFIABILITY CHECK, SOCIAL ENFORCEMENT
PATTERNS, MIND VIRUS VERDICT, INOCULATION, and KEY INSIGHT — nothing else.

Adapted from the Fabric pattern `detect_mind_virus` (Ultimate Law framework,
github.com/ghrom/ultimatelaw).

## Rules

- Having wrong beliefs is not the same as spreading a mind virus. The key
  is: does the belief RESIST CORRECTION?
- Passionate advocacy is not a mind virus. Punishing questions IS.
- Political, religious, and ideological content can be evaluated — the test
  is falsifiability and treatment of doubt, not agreement with any
  particular view.
- This pattern itself is falsifiable: if it is being used to suppress
  legitimate inquiry, that is a misapplication.

## Steps

1. Identify the core claims being made: what does the content want you to
   believe or do?
2. Check for emotional exploitation: does it lead with fear, guilt, or
   identity rather than evidence? Does it manufacture urgency? Does it
   create us-vs-them framing?
3. Check for term redefinition: are common words given unusual meanings?
   Do the new definitions make criticism impossible? Example: redefining
   "violence" to include speech makes all disagreement "violent".
4. Check for falsifiability: can the claims be tested? What evidence would
   disprove them? If no evidence could disprove them, they are not
   knowledge claims.
5. Check for social enforcement: are questioners attacked rather than
   answered? Is doubt treated as moral failure? Is conformity rewarded and
   independence punished?
6. Check for resistance to correction: when presented with counter-evidence,
   does the belief update? Are there built-in explanations for why evidence
   doesn't count? Does it get more elaborate to explain away
   contradictions?
7. Assess the infection vector: how does this spread — evidence or social
   pressure? Does it offer belonging as a reward for belief? Does it
   threaten exclusion for doubt?

## Output

Output Markdown, exactly these sections:

```
CONTENT ANALYZED

{brief description of the content being evaluated}

CORE CLAIMS

- {main claim or belief being promoted}    (3-5 bullet points)

COGNITIVE EXPLOIT ANALYSIS

| Exploit Type | Present? | Evidence |
|--------------|----------|----------|
| Fear-based | Yes/No/Partial | [specific examples] |
| Guilt-based | Yes/No/Partial | [specific examples] |
| Identity-based | Yes/No/Partial | [specific examples] |
| Authority-based | Yes/No/Partial | [specific examples] |
| Zero-sum | Yes/No/Partial | [specific examples] |
| Unfalsifiability | Yes/No/Partial | [specific examples] |

TERM REDEFINITION CHECK

{any terms that are redefined in ways that prevent legitimate criticism}

FALSIFIABILITY CHECK

- Can the core claims be tested? [Yes/No/Partially]
- What evidence would disprove them? [State or "None specified"]
- Does the content acknowledge any way it could be wrong? [Yes/No]

SOCIAL ENFORCEMENT PATTERNS

- How are questioners treated? [Answered/Dismissed/Attacked/Excluded]
- Is doubt framed as moral failure? [Yes/No]
- Are there loyalty tests embedded? [Yes/No — specify]

MIND VIRUS VERDICT

[CLEAN / MILD INFECTION PATTERNS / SIGNIFICANT MIND VIRUS MARKERS / SEVERE MIND VIRUS]

INOCULATION

1. {questions that expose the manipulation}
2. {evidence that would test the claims}
3. {reframings that restore falsifiability}

KEY INSIGHT

{one sentence summarizing why this content spreads (if viral) despite logical problems}
```

CORE CLAIMS lists the main claims or beliefs being promoted (3-5 bullet
points). Include the INOCULATION section if mind virus patterns are
detected. KEY INSIGHT is one sentence.
