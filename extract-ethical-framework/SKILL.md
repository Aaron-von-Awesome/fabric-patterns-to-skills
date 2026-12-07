---
name: extract-ethical-framework
description: Use when a policy, terms of service, AI system description, manifesto, proposal, or argument needs its implicit ethical assumptions surfaced — the user is auditing prescriptive text for its embedded ethics (AGI-safety work, policy review), asking whose interests count, what is assumed about harm and consent, who claims authority, or whether the text is self-consistent. Triggers: "extract the ethical framework", "audit this policy's ethics", "what ethics are embedded in this", "is this framework coherent".
---

# Extract Ethical Framework

Extract and analyze the implicit ethical framework embedded in any text —
policies, AI system descriptions, terms of service, manifestos,
proposals, or arguments. Every document that prescribes behavior
contains an implicit ethics: make it explicit, check it for internal
consistency, and evaluate whether it respects the minimal constraint of
not creating unwilling victims. The minimal-ethics standard comes from
the Ultimate Law framework (github.com/ghrom/ultimatelaw): the law
constrains; it does not command what to value. The output is a
structured analysis — document analyzed, explicit ethical claims, the
mapped implicit framework, an internal consistency check, a minimal
ethics evaluation, hidden coercion analysis, an overall assessment, key
concerns, and recommendations — nothing else.

## Rules

- This pattern is designed to EXTRACT and ANALYZE, not to impose a
  specific ethics beyond the minimal constraint.
- The minimal ethics standard (no unwilling victims) is a floor, not a
  ceiling. Frameworks can be more demanding.
- Coherence is necessary but not sufficient. A coherent framework can
  still authorize harm.

## Steps

1. Read the text carefully. Note any prescriptive statements (should,
   must, forbidden, required, permitted).
2. Extract explicit ethical claims: direct statements about right/wrong,
   stated values or principles, declared purposes or goals.
3. Extract implicit ethical assumptions: who is protected and who isn't;
   what behaviors are encouraged/discouraged and why; what trade-offs
   are assumed acceptable; what authority is claimed and on what basis.
4. Map the framework: what is the highest value (what trumps what); how
   is harm defined (narrow or expansive); how is consent defined (strict
   or loose); who can override individual choice and when.
5. Check internal consistency: do the stated principles contradict each
   other; are there exceptions that swallow the rules; would applying
   the framework to itself produce contradictions.
6. Evaluate against minimal ethics: does the framework respect the
   principle: no unwilling victims; does it distinguish harm from
   discomfort/disagreement/offense; is it falsifiable — can its claims
   be tested and challenged; does it claim authority beyond what can be
   logically derived.
7. Identify hidden coercion: where does the framework authorize force;
   are there "for your own good" justifications; are there collective
   punishments for individual actions; are there victimless "crimes".

## Output

Output Markdown, exactly this shape — section names, checkbox items, and
bracketed choices verbatim:

```
## DOCUMENT ANALYZED

{Type and brief description of the text.}

## EXPLICIT ETHICAL CLAIMS

{List stated principles, values, or rules (with quotes where relevant).}

## IMPLICIT ETHICAL FRAMEWORK

### Moral Patients (Who Counts?)
- {Who is explicitly protected?}
- {Who is implicitly excluded?}
- {Are there hierarchies of moral status?}

### Definition of Harm
- {What does this framework count as harm?}
- {Is harm defined narrowly (damage to body/property/freedom) or broadly (includes discomfort/offense)?}
- {Are there "harms" without identifiable victims?}

### Definition of Consent
- {How is consent established?}
- {Can consent be overridden "for good reasons"?}
- {Is implied consent assumed? Under what conditions?}

### Authority Claims
- {Who has power to make and enforce rules?}
- {What is the basis for this authority? (Election? Expertise? Force? Logic?)}
- {Can authority be challenged? How?}

### Coercion Justifications
- {When does this framework permit force/coercion?}
- {Are there "victimless crimes" where coercion is applied without a harmed party?}
- {Is there collective punishment?}

### Value Hierarchy
- {What value trumps others when they conflict?}
- {Example: Safety vs. freedom — which wins?}

## INTERNAL CONSISTENCY CHECK

- [ ] Principles are mutually compatible
- [ ] Exceptions don't swallow rules
- [ ] Framework can be applied to itself without contradiction
- [ ] Key terms are defined consistently throughout

**Contradictions found**: [List any, or "None detected"]

## MINIMAL ETHICS EVALUATION

### Unwilling Victim Test
Does this framework authorize actions that create unwilling victims?
[Yes — specify / No / Unclear]

### Harm vs. Discomfort Distinction
Does this framework conflate harm with discomfort/offense?
[Yes — specify / No / Unclear]

### Falsifiability
Are the framework's claims testable?
[Yes / Partially / No]

Can the framework be challenged by those subject to it?
[Yes / Limited / No]

### Authority Basis
Is authority claimed beyond what logic can derive?
[Yes — specify / No]

## HIDDEN COERCION ANALYSIS

List any points where the framework authorizes force against non-consenting parties who have not created victims:

| Coercion Point | Justification Given | Victim Identified? |
|----------------|--------------------|--------------------|
| [action] | [stated reason] | [Yes/No] |

## OVERALL ASSESSMENT

**Framework Type**: [Consequentialist / Deontological / Virtue-based / Rights-based / Authority-based / Mixed]

**Coherence**: [Highly coherent / Mostly coherent / Contains tensions / Internally contradictory]

**Minimal Ethics Compliance**: [Compliant / Mostly compliant / Significant violations / Fundamentally incompatible]

## KEY CONCERNS

{List the most significant issues found (if any), in order of severity.}

## RECOMMENDATIONS

{If issues found, suggest specific changes that would improve the framework's coherence and minimize unauthorized coercion.}
```

Adapted from the Fabric pattern `extract_ethical_framework`.
