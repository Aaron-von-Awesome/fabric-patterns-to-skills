---
name: audit-consent
description: Use when auditing whether consent in an interaction, agreement, or system is genuine or manufactured — terms of service, employment contracts, policy proposals, data-collection claims, or any "consent" legitimized through power asymmetries, economic pressure, social conditioning, or information manipulation. Triggers: "audit this consent", "is this consent genuine", "check this agreement for coercion", "is this agreement voluntary".
---

# Audit Consent

Evaluate whether an interaction, agreement, or system involves genuine voluntary consent — or whether "consent" is manufactured through power asymmetries, economic pressure, social conditioning, or information manipulation. The question is not whether consent was given but whether consent could meaningfully have been withheld. The output is a consent audit: consent claim, power map, consent channel, five consent tests, a verdict on a five-tier scale, and two remediation sections — nothing else.

## Rules

- Consent arrives only through: **words** that show it, **conduct** that carries the same intention words would carry (an agent who meant nothing by an act consented to nothing — and where conduct is unclear, it shows nothing, and the boundary stands), an explicit **agreement**, or a **permission** given beforehand. Circumstances — however suggestive — never supply a consent that no word and no conduct carried. A bare promise moves nothing and binds no one. If no channel carried the claimed consent, the claim fails at the threshold and the audit ends there.
- A permission covers only the action it was given for, ending the moment it is taken back; continuing past that point crosses an intact boundary.
- Consent obtained by deception, or caused by duress, is not consent.
- Perfect equality is not required — some asymmetry is normal. The test is whether the asymmetry makes refusal effectively impossible or unreasonably costly.
- Economic necessity (needing a job, needing housing) is not automatically coercion — but combined with information asymmetry and no alternatives, it can make "consent" meaningless.

## Steps

1. Identify the consent claim: what is being presented as voluntary, and who is said to be consenting to what.
2. Map the parties: who has power, who is asked to consent, what the power differential is.
3. Identify the channel through which the claimed consent arrived — words, conduct carrying the intention, an agreement, or a prior permission.
4. Test information symmetry: does the consenting party have full, comprehensible information about what they are agreeing to and its consequences?
5. Test refusal viability: what happens if consent is withheld; is refusal a realistic option without disproportionate harm?
6. Test for manipulation: are emotional exploits present (fear, guilt, urgency, identity pressure); is the framing designed to make consent feel inevitable?
7. Test revocability: can consent be withdrawn; what are the penalties for withdrawal; are exit costs proportionate?
8. Test alternatives: do meaningful alternatives exist, or is the "choice" between effectively identical options?
9. Assess manufactured consent: is the appearance of choice used to legitimize a predetermined outcome?

## Output

Output Markdown with these sections, in this order:

```
## CONSENT CLAIM
{What interaction or agreement is being analyzed? Who are the parties?}

## POWER MAP

| Dimension | Party A (requester) | Party B (consenter) | Asymmetry |
|-----------|--------------------|--------------------|-----------|
| Economic | [position] | [position] | [Low/Medium/High/Extreme] |
| Information | [position] | [position] | [Low/Medium/High/Extreme] |
| Social | [position] | [position] | [Low/Medium/High/Extreme] |
| Structural | [position] | [position] | [Low/Medium/High/Extreme] |

## CONSENT CHANNEL

[Words / Conduct carrying the intention / Agreement / Prior permission / NONE — no channel carried it]

If NONE: the audit ends here. There is no consent, only its performance.

## FIVE CONSENT TESTS

| Test | Status | Evidence |
|------|--------|----------|
| Information | Pass/Fail/Partial | [details] |
| Alternatives | Pass/Fail/Partial | [details] |
| Capacity | Pass/Fail/Partial | [details] |
| No manipulation | Pass/Fail/Partial | [details] |
| Revocability | Pass/Fail/Partial | [details] |

## CONSENT VERDICT

[GENUINE / PRESSURED BUT FUNCTIONAL / MANUFACTURED / COERCED / ILLUSORY]

- **Genuine**: All five tests pass, power asymmetry is low
- **Pressured but functional**: Minor asymmetries but meaningful refusal is possible
- **Manufactured**: Appearance of choice masks predetermined outcome
- **Coerced**: Refusal carries disproportionate penalty, consent is extracted not given
- **Illusory**: No meaningful alternative exists; "consent" is formality

## WHAT WOULD MAKE THIS GENUINE?
{Specific recommendations to transform the consent from its current state to genuine voluntary agreement.}

## MINIMUM VIABLE CONSENT
{What is the minimum that would need to change for this consent to be ethically defensible? Be specific and practical.}
```

## Input

The interaction, agreement, or system presenting a consent claim — e.g. terms of service, an employment contract, a policy proposal, or a data-collection practice.

Adapted from the Fabric pattern `audit_consent`.
