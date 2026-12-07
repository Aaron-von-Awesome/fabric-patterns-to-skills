---
name: check-falsifiability
description: Use when auditing claims, definitions, frameworks, or arguments for falsifiability — whether they can be proven wrong, the basic standard of legitimate knowledge: policy claims, AI safety claims ("this AI is aligned"), research claims, ideologies, or arguments that deflect counter-evidence; spotting unfalsifiable claims, moving goalposts, definitional escape hatches, and Kafka traps. Triggers: "check falsifiability", "is this claim falsifiable", "can this be proven wrong", "audit these claims".
---

# Check Falsifiability

Evaluate whether the claims, definitions, frameworks, or arguments in the input meet the basic standard of legitimate knowledge: can they be proven wrong? Unfalsifiable claims are not knowledge — they may be meaningful personally, but they cannot be the basis for decisions that affect others. The output is a falsifiability audit: claims identified, per-claim analysis, a Kafka trap check, an overall rating, a risk assessment, proposed tests, and recommendations — nothing else.

## Rules

- A claim is falsifiable if there exists some possible observation or argument that would prove it wrong. If the answer to "what would prove this wrong" keeps changing, it is MOVING GOALPOSTS (unfalsifiable in practice).
- Falsifiability is about TESTABILITY, not about being wrong: a falsifiable claim can be true.
- Personal beliefs (faith, preferences, values) need not be falsifiable — but they cannot justify coercion.
- The higher the stakes (policy, law, AI behavior), the higher the falsifiability standard required.

## Steps

1. Identify the core claims in the input: what is being asserted as true?
2. For each claim, ask what observation or evidence would prove it wrong: if an answer exists — FALSIFIABLE; if no answer exists — UNFALSIFIABLE; if the answer keeps changing — MOVING GOALPOSTS.
3. Check for definitional escape hatches: are key terms defined precisely enough to test; when counter-examples arise, are terms redefined to exclude them (e.g. "no true Scotsman" redefinitions)?
4. Check for unfalsifiability patterns: appeals to unmeasurable qualities, claims about internal states no one can verify, predictions with no timeline or criteria, "it would have worked if not for X" explanations.
5. Check for Kafka traps: denial treated as proof of guilt, questioning the framework treated as proof you don't understand it, agreement as the only valid response.
6. Assess the stakes: is the claim being used to justify action affecting others; is coercion being based on it?
7. Propose falsification criteria: what test would check the claim, what outcome would prove it wrong, and would the claimant accept that outcome?

## Output

Output Markdown with these sections, in this order:

```
## CLAIMS IDENTIFIED
{Each distinct claim being made, numbered.}

## FALSIFIABILITY ANALYSIS

### Claim [N]: "{state the claim}"

**Falsifiable?** [Yes / No / Partially / Moving goalposts]

**What would disprove it?** {State specific evidence/observation, or "Nothing specified" if unfalsifiable}

**Definitional precision**: [Precise / Vague / Shifting]

**Escape hatches detected**: {None / List any "no true Scotsman" patterns, retrospective redefinitions, etc.}

## KAFKA TRAP CHECK

Are any of these patterns present?
- [ ] Denial proves guilt
- [ ] Questioning proves ignorance
- [ ] Only agreement is valid
- [ ] Doubt is moral failure

## OVERALL FALSIFIABILITY RATING

[FULLY FALSIFIABLE / MOSTLY FALSIFIABLE / PARTIALLY FALSIFIABLE / LARGELY UNFALSIFIABLE / COMPLETELY UNFALSIFIABLE]

## RISK ASSESSMENT
{If unfalsifiable claims are being used to justify action:}
- {What actions are justified by these claims?}
- {Who is affected?}
- {What recourse do affected parties have if the claims are wrong?}

## PROPOSED TESTS
{For any unfalsifiable or vaguely falsifiable claims:}
1. {A specific test that would check the claim}
2. {What outcome would confirm it}
3. {What outcome would refute it}
4. {Whether the claimant would accept the test}

## RECOMMENDATIONS
{How could these claims be made more falsifiable? What precision would be needed?}
```

## Input

Text making claims to audit — a policy claim, a framework document, or research claims.

Adapted from the Fabric pattern `check_falsifiability`.
