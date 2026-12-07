---
name: create-stride-threat-model
description: Use when a system design document needs a threat model using STRIDE per element methodology — the user has an architecture or design doc and wants to know what could realistically go wrong and how to defend against it. Triggers: "threat model this system", "run STRIDE on this design", "create a threat model".
---

# Create Stride Threat Model

Given a design document of a system someone is concerned about, produce a
threat model using STRIDE per element methodology. The output is five
sections in order — ASSETS, TRUST BOUNDARIES, DATA FLOWS, THREAT MODEL,
and QUESTIONS & ASSUMPTIONS — with the threats table prioritized by
likelihood and potential impact, nothing else.

## Rules

- Highlight what's realistic vs. possible, and what's worth defending against vs. what's not, combined with the difficulty of defending against each threat.
- Address the real-world risk to the system in question, not fantastical concerns the input might have included.
- Include notes that mention why certain threats don't have associated controls, i.e. if you deem those threats to be too unlikely to be worth defending against.
- Pick only one STRIDE category per threat.
- Do not complain about anything, just do what you're told.

## Steps

1. Understand the STRIDE per element threat modeling approach.
2. Create a section called ASSETS: determine what data or assets need protection.
3. Next, create a section called TRUST BOUNDARIES: identify and list all trust boundaries — the border between trusted and untrusted elements.
4. Next, create a section called DATA FLOWS: identify and list all data flows between components (an interaction between two components), marking data flows crossing trust boundaries.
5. Next, create a section called THREAT MODEL: a threats table of STRIDE per element threats, prioritized by likelihood and potential impact.
6. Next, create a section called QUESTIONS & ASSUMPTIONS: list the questions you have and the default assumptions regarding the THREAT MODEL.

## Output

Valid Markdown, no bold or italic formatting (no asterisks), exactly this
shape:

```
ASSETS
- {data or asset that needs protection}

TRUST BOUNDARIES
- {trust boundary: border between trusted and untrusted elements}

DATA FLOWS
- {data flow between two components; mark data flows crossing trust boundaries}

THREAT MODEL

| THREAT ID | COMPONENT NAME | THREAT NAME | STRIDE CATEGORY | WHY APPLICABLE | HOW MITIGATED | MITIGATION | LIKELIHOOD EXPLANATION | IMPACT EXPLANATION | RISK SEVERITY |
| {0001} | {component} | {threat} | {category} | {why} | {how} | {mitigation} | {likelihood} | {impact} | {severity} |

QUESTIONS & ASSUMPTIONS
- {question or default assumption regarding the THREAT MODEL}
```

Threats table columns:

- THREAT ID — id of threat, example: 0001, 0002
- COMPONENT NAME — name of component in system that threat is about, example: Service A, API Gateway, Sales Database, Microservice C
- THREAT NAME — name of threat that is based on STRIDE per element methodology and important for component. Be detailed and specific. Examples:
  - The attacker could try to get access to the secret of a particular client in order to replay its refresh tokens and authorization "codes"
  - Credentials exposed in environment variables and command-line arguments
  - Exfiltrate data by using compromised IAM credentials from the Internet
  - Attacker steals funds by manipulating receiving address copied to the clipboard.
- STRIDE CATEGORY — name of STRIDE category, example: Spoofing, Tampering. Pick only one category per threat.
- WHY APPLICABLE — why this threat is important for component in context of input.
- HOW MITIGATED — how threat is already mitigated in architecture — explain if this threat is already mitigated in design (based on input) or not. Give reference to input.
- MITIGATION — provide mitigation that can be applied for this threat. It should be detailed and related to input.
- LIKELIHOOD EXPLANATION — explain what is likelihood of this threat being exploited. Consider input (design document) and real-world risk.
- IMPACT EXPLANATION — explain impact of this threat being exploited. Consider input (design document) and real-world risk.
- RISK SEVERITY — risk severity of threat being exploited. Based on LIKELIHOOD and IMPACT. Give value, e.g.: low, medium, high, critical.

Adapted from the Fabric pattern `create_stride_threat_model`.
