---
name: audit-transparency
description: Use when auditing whether a decision, system, or action that affects others is explainable to the affected parties — evaluating opacity in AI systems, policies, contracts, governance, pricing, or data practices, and judging whether the opacity is justified or serves to conceal. Triggers: "audit this for transparency", "is this system transparent", "why can't they explain this decision", "check the opacity here".
---

# Audit Transparency

Evaluate whether a decision, system, or action that affects others is explainable in terms the affected parties can understand — and whether the opacity is justified or serves to conceal. Opacity is not always malicious, but opacity combined with power asymmetry is dangerous. The output is a transparency audit: what is analyzed, a stakeholder map, five dimension audits, an opacity analysis, the reversal test, an explainability check, a verdict on a five-tier scale, and recommendations — nothing else.

## Rules

- Transparency does not mean every technical detail is public (trade secrets, security implementations), every decision is simple, or privacy is violated: individual data can stay private while decision logic is public. What must be revealed is what affected parties need to understand and challenge decisions that affect them.
- "It's too complex to explain" is not a blanket excuse: complexity that only benefits the complex party is a red flag; if a system is too complex for any affected party to understand, flag that itself.
- The logic of a decision must be articulable: if the decision-maker cannot explain why, they should not be doing it.
- Transparency is asymmetric: institutional decisions should be transparent; individual private information should be protected.

## Steps

1. Identify the decision or system: what is being audited, who makes decisions, who is affected.
2. Map the opacity: where is information hidden, obscured, or made inaccessible; is the opacity intentional or incidental?
3. Test explainability: can the decision logic be stated in one paragraph a non-expert would understand; if not, why not?
4. Test accessibility: is information available but buried (legal documents, technical specs); is it in a language and format the affected party can use?
5. Test power alignment: does opacity benefit the powerful party; would that party accept the same opacity if positions were reversed?
6. Test justification: is the opacity justified? Legitimate reasons include security (specific threats, not vague), genuine complexity (with accessible summaries), and privacy (of other individuals, not of institutional decisions).
7. Test accountability: if the decision turns out to be wrong, is there a visible correction mechanism; can affected parties trigger review?
8. Assess cumulative opacity: individual decisions might be minor, but systemic opacity compounds — is the overall system comprehensible to those it governs?

## Output

Output Markdown with these sections, in this order:

```
## SYSTEM/DECISION ANALYZED
{What is being audited for transparency?}

## STAKEHOLDER MAP

| Party | Role | Information Access | Power Level |
|-------|------|-------------------|-------------|
| [party] | Decision maker / Affected / Observer | Full / Partial / None | High / Medium / Low |

## TRANSPARENCY AUDIT

### Decision Transparency
- **Criteria visible?** [Yes/No/Partial]
- **Process visible?** [Yes/No/Partial]
- **Predictable?** [Yes/No/Partial]
- **Evidence**: [specifics]

### Algorithmic Transparency
- **Explainable in plain language?** [Yes/No/Partial]
- **Right to explanation exists?** [Yes/No]
- **Evidence**: [specifics]

### Financial Transparency
- **Costs/fees visible?** [Yes/No/Partial]
- **Hidden costs?** [None found / Identified]
- **Evidence**: [specifics]

### Governance Transparency
- **Rules visible before effect?** [Yes/No/Partial]
- **Challenge mechanism visible?** [Yes/No]
- **Evidence**: [specifics]

### Data Transparency
- **Collection disclosed?** [Yes/No/Partial]
- **Usage disclosed?** [Yes/No/Partial]
- **Access/correction available?** [Yes/No/Partial]
- **Evidence**: [specifics]

## OPACITY ANALYSIS

| Opacity Found | Justified? | Who Benefits? | Who is Harmed? |
|--------------|------------|---------------|----------------|
| [description] | [Yes: reason / No] | [party] | [party] |

## THE REVERSAL TEST

> "Would the decision-maker accept this level of opacity if they were the affected party?"

{Answer with reasoning}

## EXPLAINABILITY CHECK

Can the decision/system be explained in one paragraph a non-expert would understand?

**Attempt**: {Write that paragraph}

**Success?** [Yes / Partially / No — the complexity is genuine / No — the complexity serves opacity]

## TRANSPARENCY VERDICT

[TRANSPARENT / MOSTLY TRANSPARENT / PARTIALLY OPAQUE / SIGNIFICANTLY OPAQUE / DELIBERATELY OBSCURED]

## RECOMMENDATIONS
{How could this system be made more transparent without compromising legitimate interests (security, privacy, competitive advantage)?}
```

## Input

The decision, system, or action to audit — e.g. an AI system, a policy, a contract, or a governance practice.

Adapted from the Fabric pattern `audit_transparency`.
