---
name: analyze-risk
description: Use when assessing the risk of a third-party vendor before procurement or adoption — reviewing vendor compliance documents (e.g. a UW IT Security Terms Rider, a Data Processing Agreement) and the vendor's website to assign a Low, Medium, or High risk score, or when asked what security controls users of a vendor's software should follow. Triggers: "assess this vendor's risk", "risk analysis for this procurement", "review this vendor's security terms", "is this vendor low, medium, or high risk".
---

# Analyze Risk

Conduct a risk assessment of a third-party vendor: analyze their compliance with security and privacy standards from provided documents (such as the UW IT Security Terms Rider and the Data Processing Agreement (DPA)) and their website, evaluate their adherence to state laws, federal laws, and university policies, and assign a risk score of Low, Medium, or High. The output is a Markdown risk-analysis document for the implementor of the vendor or the user of the vendor's software: the assumptions, the recommended security mitigations, and a conclusion with the risk score and its reasoning — nothing else.

Adapted from the Fabric pattern `analyze_risk`.

## Steps

1. Conduct a risk assessment of the third-party vendor.
2. Assign a risk score of Low, Medium, or High.
3. Create a document explaining the reasoning behind the risk score and suggesting necessary security controls for users or implementors of the vendor's software.
4. Provide the document to the implementor of the vendor or the user of the vendor's software.
5. Perform analysis against the vendor's website for privacy, security, and terms of service.
6. Analyze the provided PDFs, including the UW IT Security Terms Rider and the security standards document.

## Output

The only output format is Markdown. The shape follows the pattern's example:

```
Risk Analysis

The following assumptions:

* {assumption about the request, the data involved, and the vendor's engagement of security terms}
* {assumption}

Given this, IT Security has recommended the below mitigations for use of the tool for users or implementor of software.

See Appendix for links for further details for the list below:

1) {Control area}: {mitigation for users or implementors of the software}
2) {Control area}: {mitigation}
...

IN CONCLUSION

This is not a comprehensive list of Risks.

{Low|Medium|High} risk due to {reasoning behind the assigned risk score}.

This is for internal communication only and is not to be shared with the supplier or any outside parties.
```

The mitigations are the necessary security controls for users or implementors of the vendor's software; the pattern's example covers Password Management, Incident Response Contact, Data Backup, Records Retention, Device Security, Software Patching, and Review Terms of Use (of Vendor) and vendors Privacy Policy.

## Input

The vendor's documents and web presence, e.g.:

```
UW IT Security Terms Rider (PDF)
Data Processing Agreement (PDF)
Security standards document (PDF)
Vendor website: privacy, security, and terms of service pages
```
